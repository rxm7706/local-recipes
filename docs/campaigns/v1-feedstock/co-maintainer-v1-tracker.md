# Co-maintainer v1 feedstock tracker

Tracker and manual plan. Check a box when that step is done for that feedstock. A later automation run can find each box by the `feedstock:` and `step:` markers in the comment and change `[ ]` to `[x]`.

Counted from conda-forge `main` on 2026-12-13.

Brought in line on 2026-12-14: every feedstock in the still-`meta.yaml` list has an `rxm7706` `v1` branch, and a local recipe that was behind conda-forge now shows that conda-forge version.

| Group | Count |
|---|---:|
| Still `meta.yaml` | 55 |
| Already `recipe.yaml` | 244 |
| Recipe file missing on conda-forge | 0 |
| Total | 299 |

Build number `0` means this branch also changes the package version, so the pull request checklist resets the build number. Any other build number means the version is unchanged and the build number was bumped.

`maintainers` is the feedstock maintainer list, with `@rxm7706` first. `bot` is the `bot:` block on conda-forge `main`: `automerge` when automerge is true, then the `inspection` value, then `check_solvable` and `run_deps_from_wheel` when those are true. `none` means that block is absent.

`v1 branch: no` means `rxm7706/<name>-feedstock` does not have `v1` yet. The compare link needs that branch.

## Steps for one feedstock

1. Open the link **Open the draft pull request**. The title is `Convert recipe from meta.yaml to v1 recipe.yaml`. On the green button, choose **Create draft pull request**. GitHub does not start the pull request as a draft from the link alone.
2. On the new pull request, comment exactly `@conda-forge-admin, please rerender`.
3. Wait until a commit whose subject starts with `MNT:` is on the branch and no check is still pending. A linux failure before that commit is the rerender, not the recipe.
4. Read the newest conda-forge-admin linter comment. Continue only when it says the recipes are in excellent condition and lists no hints. A hint is fixed on the branch and the comment step is repeated. A failing linter is a real error and is fixed before the pull request leaves draft.
5. When the checks are green and the linter is excellent, mark the step `checks-green`.
6. Move the pull request out of draft.
7. Leave time for the other maintainers to review.
8. Merge with `gh pr merge <n> --repo conda-forge/<name>-feedstock --merge`. Do not squash, rebase, or use admin.

The rerender box inside the pull request body stays unchecked until the `MNT:` commit exists. The build-number boxes are already set for you.

## Checkbox ids

| Id | Meaning |
|---|---|
| `draft-pr-opened` | Draft pull request opened |
| `rerender-requested` | Rerender comment posted |
| `rerender-landed` | `MNT:` commit is on the branch and checks are no longer pending |
| `linter-excellent` | Newest linter comment has no hints |
| `checks-green` | Checks are green after the rerender |
| `ready-for-review` | Pull request is no longer a draft |
| `co-maintainer-review` | Co-maintainers have had time to review |
| `merged` | Merged with a merge commit |


## Still meta.yaml on conda-forge (55)

### askbot

<!-- feedstock: askbot-feedstock role: convert version: 0.14.0 build: 0 version_changed: true maintainers: rxm7706, mxr-conda bot: automerge v1: yes -->
- version `0.14.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mxr-conda
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/askbot-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/askbot-feedstock/tree/v1

- [ ] <!-- feedstock: askbot-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: askbot-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: askbot-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: askbot-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: askbot-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: askbot-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: askbot-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: askbot-feedstock step: merged --> Merged with a merge commit

### django-haystack

<!-- feedstock: django-haystack-feedstock role: convert version: 3.4.0 build: 1 version_changed: false maintainers: rxm7706, scopatz bot: none v1: yes -->
- version `3.4.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @scopatz
- bot: none
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/django-haystack-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-haystack-feedstock/tree/v1

- [ ] <!-- feedstock: django-haystack-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-haystack-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-haystack-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-haystack-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-haystack-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-haystack-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-haystack-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-haystack-feedstock step: merged --> Merged with a merge commit

### fs.googledrivefs

<!-- feedstock: fs.googledrivefs-feedstock role: convert version: 3.0.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-all v1: yes -->
- version `3.0.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-all
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/fs.googledrivefs-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/fs.googledrivefs-feedstock/tree/v1

- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: fs.googledrivefs-feedstock step: merged --> Merged with a merge commit

### json5

<!-- feedstock: json5-feedstock role: convert version: 0.17.3 build: 1 version_changed: false maintainers: rxm7706, ian-r-rose bot: automerge v1: yes -->
- version `0.17.3`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @ian-r-rose
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/json5-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/json5-feedstock/tree/v1

- [ ] <!-- feedstock: json5-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: json5-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: json5-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: json5-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: json5-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: json5-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: json5-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: json5-feedstock step: merged --> Merged with a merge commit

### micropip

<!-- feedstock: micropip-feedstock role: convert version: 0.12.0 build: 0 version_changed: true maintainers: rxm7706, jtpio, yuvipanda bot: none v1: yes -->
- version `0.12.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jtpio, @yuvipanda
- bot: none
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/micropip-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/micropip-feedstock/tree/v1

- [ ] <!-- feedstock: micropip-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: micropip-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: micropip-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: micropip-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: micropip-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: micropip-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: micropip-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: micropip-feedstock step: merged --> Merged with a merge commit

### mssql-django

<!-- feedstock: mssql-django-feedstock role: convert version: 2.0.0 build: 0 version_changed: true maintainers: rxm7706, cshaley bot: automerge, update-grayskull v1: yes -->
- version `2.0.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-grayskull
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/mssql-django-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/mssql-django-feedstock/tree/v1

- [ ] <!-- feedstock: mssql-django-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: mssql-django-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: mssql-django-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: mssql-django-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: mssql-django-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: mssql-django-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: mssql-django-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: mssql-django-feedstock step: merged --> Merged with a merge commit

### openllm-playground

<!-- feedstock: openllm-playground-feedstock role: convert version: 0.4.44 build: 2 version_changed: false maintainers: rxm7706, conda-forge/openllm-client, conda-forge/openllm-core, conda-forge/openllm bot: automerge v1: yes -->
- version `0.4.44`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/openllm-client, @conda-forge/openllm-core, @conda-forge/openllm
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/openllm-playground-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openllm-playground-feedstock/tree/v1

- [ ] <!-- feedstock: openllm-playground-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openllm-playground-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openllm-playground-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openllm-playground-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openllm-playground-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openllm-playground-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openllm-playground-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openllm-playground-feedstock step: merged --> Merged with a merge commit

### opentelemetry-api

<!-- feedstock: opentelemetry-api-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, marcelotrevisani bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @marcelotrevisani
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-api-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-api-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-api-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-api-feedstock step: merged --> Merged with a merge commit

### opentelemetry-distro

<!-- feedstock: opentelemetry-distro-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, goatmale bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @goatmale
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-distro-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-distro-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-distro-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-jaeger

<!-- feedstock: opentelemetry-exporter-jaeger-feedstock role: convert version: 1.21.0 build: 2 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.21.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-jaeger-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-jaeger-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-jaeger-proto-grpc

<!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock role: convert version: 1.21.0 build: 2 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.21.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-jaeger-proto-grpc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-jaeger-proto-grpc-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-proto-grpc-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-jaeger-thrift

<!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock role: convert version: 1.21.0 build: 2 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.21.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-jaeger-thrift-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-jaeger-thrift-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-jaeger-thrift-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-opencensus

<!-- feedstock: opentelemetry-exporter-opencensus-feedstock role: convert version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-opencensus-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-opencensus-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-opencensus-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-otlp-proto-common

<!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, conda-forge/opentelemetry-proto, mariusvniekerk, pb01ka bot: automerge v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/opentelemetry-proto, @mariusvniekerk, @pb01ka
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-otlp-proto-common-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-otlp-proto-common-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-common-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-zipkin

<!-- feedstock: opentelemetry-exporter-zipkin-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-zipkin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-zipkin-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-zipkin-json

<!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-zipkin-json-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-zipkin-json-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-json-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-zipkin-proto-http

<!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-zipkin-proto-http-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-zipkin-proto-http-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-zipkin-proto-http-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-aiopg

<!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-aiopg-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-aiopg-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-aiopg-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-asgi

<!-- feedstock: opentelemetry-instrumentation-asgi-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-instrumentation, conda-forge/opentelemetry-api, conda-forge/opentelemetry-semantic-convention, conda-forge/opentelemetry-util-http bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-instrumentation, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-semantic-convention, @conda-forge/opentelemetry-util-http
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-asgi-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-asgi-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-asgi-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-boto

<!-- feedstock: opentelemetry-instrumentation-boto-feedstock role: convert version: 0.61b0 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.61b0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-boto-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-boto-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-botocore

<!-- feedstock: opentelemetry-instrumentation-botocore-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-botocore-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-botocore-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-botocore-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-celery

<!-- feedstock: opentelemetry-instrumentation-celery-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-celery-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-celery-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-celery-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-dbapi

<!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-dbapi-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-dbapi-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-dbapi-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-django

<!-- feedstock: opentelemetry-instrumentation-django-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-django-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-django-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-django-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-elasticsearch

<!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock role: convert version: 0.64b0 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.64b0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-elasticsearch-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-elasticsearch-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-elasticsearch-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-falcon

<!-- feedstock: opentelemetry-instrumentation-falcon-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-falcon-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-falcon-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-falcon-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-flask

<!-- feedstock: opentelemetry-instrumentation-flask-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-flask-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-flask-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-flask-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-grpc

<!-- feedstock: opentelemetry-instrumentation-grpc-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-grpc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-grpc-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-grpc-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-httpx

<!-- feedstock: opentelemetry-instrumentation-httpx-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api, conda-forge/opentelemetry-instrumentation, conda-forge/opentelemetry-semantic-conventions, conda-forge/opentelemetry-util-http bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-instrumentation, @conda-forge/opentelemetry-semantic-conventions, @conda-forge/opentelemetry-util-http
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-httpx-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-httpx-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-httpx-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-mysql

<!-- feedstock: opentelemetry-instrumentation-mysql-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-mysql-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-mysql-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-mysql-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-psycopg2

<!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, conda-forge/opentelemetry-api, mariusvniekerk bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/opentelemetry-api, @mariusvniekerk
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-psycopg2-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-psycopg2-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-psycopg2-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-pymemcache

<!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock role: convert version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-pymemcache-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-pymemcache-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymemcache-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-pymongo

<!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-pymongo-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-pymongo-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-pymongo-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-pyramid

<!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-pyramid-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-pyramid-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-pyramid-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-requests

<!-- feedstock: opentelemetry-instrumentation-requests-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-requests-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-requests-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-requests-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-sklearn

<!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock role: convert version: 0.46b0 build: 2 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.46b0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-sklearn-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-sklearn-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-sklearn-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-sqlalchemy

<!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-sqlalchemy-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-sqlalchemy-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlalchemy-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-sqlite3

<!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-sqlite3-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-sqlite3-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-sqlite3-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-system-metrics

<!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, conda-forge/opentelemetry-instrumentation, conda-forge/opentelemetry-api, conda-forge/opentelemetry-sdk bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/opentelemetry-instrumentation, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-sdk
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-system-metrics-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-system-metrics-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-system-metrics-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-tornado

<!-- feedstock: opentelemetry-instrumentation-tornado-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-tornado-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-tornado-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-tornado-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-urllib3

<!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-urllib3-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-urllib3-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-urllib3-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-wsgi

<!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api, conda-forge/opentelemetry-instrumentation, conda-forge/opentelemetry-semantic-conventions, conda-forge/opentelemetry-util-http bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-instrumentation, @conda-forge/opentelemetry-semantic-conventions, @conda-forge/opentelemetry-util-http
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-wsgi-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-wsgi-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-wsgi-feedstock step: merged --> Merged with a merge commit

### opentelemetry-propagator-jaeger

<!-- feedstock: opentelemetry-propagator-jaeger-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-propagator-jaeger-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-propagator-jaeger-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-propagator-jaeger-feedstock step: merged --> Merged with a merge commit

### opentelemetry-proto

<!-- feedstock: opentelemetry-proto-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, pb01ka, mparry, mariusvniekerk bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka, @mparry, @mariusvniekerk
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-proto-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-proto-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-proto-feedstock step: merged --> Merged with a merge commit

### opentelemetry-resource-detector-azure

<!-- feedstock: opentelemetry-resource-detector-azure-feedstock role: convert version: 0.4.0 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: none v1: yes -->
- version `0.4.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: none
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-resource-detector-azure-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-resource-detector-azure-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-resource-detector-azure-feedstock step: merged --> Merged with a merge commit

### opentelemetry-sdk

<!-- feedstock: opentelemetry-sdk-feedstock role: convert version: 1.46.1 build: 1 version_changed: false maintainers: rxm7706, pb01ka, mariusvniekerk, conda-forge/opentelemetry-api, conda-forge/opentelemetry-semantic-conventions bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: yes -->
- version `1.46.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka, @mariusvniekerk, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-semantic-conventions
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-sdk-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-sdk-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-sdk-feedstock step: merged --> Merged with a merge commit

### opentelemetry-semantic-conventions

<!-- feedstock: opentelemetry-semantic-conventions-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, timkpaine, mariusvniekerk, conda-forge/opentelemetry-api bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @timkpaine, @mariusvniekerk, @conda-forge/opentelemetry-api
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-semantic-conventions-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-semantic-conventions-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-semantic-conventions-feedstock step: merged --> Merged with a merge commit

### opentelemetry-util-http

<!-- feedstock: opentelemetry-util-http-feedstock role: convert version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api bot: automerge, check_solvable, run_deps_from_wheel v1: yes -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-util-http-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-util-http-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-util-http-feedstock step: merged --> Merged with a merge commit

### prophecy-build-tool

<!-- feedstock: prophecy-build-tool-feedstock role: convert version: 1.4.9 build: 1 version_changed: false maintainers: rxm7706, pb01ka bot: automerge v1: yes -->
- version `1.4.9`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/prophecy-build-tool-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/prophecy-build-tool-feedstock/tree/v1

- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: prophecy-build-tool-feedstock step: merged --> Merged with a merge commit

### pydeck

<!-- feedstock: pydeck-feedstock role: convert version: 0.9.4 build: 1 version_changed: false maintainers: rxm7706, ajduberstein, Jesus89 bot: automerge v1: yes -->
- version `0.9.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @ajduberstein, @Jesus89
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/pydeck-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pydeck-feedstock/tree/v1

- [ ] <!-- feedstock: pydeck-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pydeck-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pydeck-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pydeck-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pydeck-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pydeck-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pydeck-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pydeck-feedstock step: merged --> Merged with a merge commit

### pylint-django

<!-- feedstock: pylint-django-feedstock role: convert version: 2.8.0 build: 1 version_changed: false maintainers: rxm7706, anthchirp, jakirkham bot: automerge, update-grayskull v1: yes -->
- version `2.8.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @anthchirp, @jakirkham
- bot: automerge, update-grayskull
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/pylint-django-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pylint-django-feedstock/tree/v1

- [ ] <!-- feedstock: pylint-django-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pylint-django-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pylint-django-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pylint-django-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pylint-django-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pylint-django-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pylint-django-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pylint-django-feedstock step: merged --> Merged with a merge commit

### pyobjc-framework-coretext

<!-- feedstock: pyobjc-framework-coretext-feedstock role: convert version: 13.1 build: 0 version_changed: true maintainers: rxm7706, Tobias-Fischer bot: automerge v1: yes -->
- version `13.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @Tobias-Fischer
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/pyobjc-framework-coretext-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pyobjc-framework-coretext-feedstock/tree/v1

- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pyobjc-framework-coretext-feedstock step: merged --> Merged with a merge commit

### robotframework-browser

<!-- feedstock: robotframework-browser-feedstock role: convert version: 19.7.2 build: 1 version_changed: false maintainers: rxm7706, martinRenou, xylix, conda-forge/rpaframework-core bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: yes -->
- version `19.7.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @martinRenou, @xylix, @conda-forge/rpaframework-core
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/robotframework-browser-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/robotframework-browser-feedstock/tree/v1

- [ ] <!-- feedstock: robotframework-browser-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: robotframework-browser-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: robotframework-browser-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: robotframework-browser-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: robotframework-browser-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: robotframework-browser-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: robotframework-browser-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: robotframework-browser-feedstock step: merged --> Merged with a merge commit

### sentry-sdk

<!-- feedstock: sentry-sdk-feedstock role: convert version: 3.1.0 build: 1 version_changed: false maintainers: rxm7706, alippai, dgasmith, djsutherland bot: automerge v1: yes -->
- version `3.1.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @alippai, @dgasmith, @djsutherland
- bot: automerge
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/sentry-sdk-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/sentry-sdk-feedstock/tree/v1

- [ ] <!-- feedstock: sentry-sdk-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: sentry-sdk-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: sentry-sdk-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: sentry-sdk-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: sentry-sdk-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: sentry-sdk-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: sentry-sdk-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: sentry-sdk-feedstock step: merged --> Merged with a merge commit

### trufflehog

<!-- feedstock: trufflehog-feedstock role: convert version: 2.2.1 build: 4 version_changed: false maintainers: rxm7706, cshaley bot: automerge, hint-all v1: yes -->
- version `2.2.1`
- build number `4`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, hint-all
- v1 branch: yes
- [Open the draft pull request](https://github.com/conda-forge/trufflehog-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/trufflehog-feedstock/tree/v1

- [ ] <!-- feedstock: trufflehog-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: trufflehog-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: trufflehog-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: trufflehog-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: trufflehog-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: trufflehog-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: trufflehog-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: trufflehog-feedstock step: merged --> Merged with a merge commit

## Already recipe.yaml on conda-forge (244)

### ag_ui_adk

<!-- feedstock: ag_ui_adk-feedstock role: refresh version: 0.15.1 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.15.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/ag_ui_adk-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/ag_ui_adk-feedstock/tree/v1

- [ ] <!-- feedstock: ag_ui_adk-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: ag_ui_adk-feedstock step: merged --> Merged with a merge commit

### agno

<!-- feedstock: agno-feedstock role: refresh version: 3.3.2 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge v1: no -->
- version `3.3.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/agno-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/agno-feedstock/tree/v1

- [ ] <!-- feedstock: agno-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: agno-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: agno-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: agno-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: agno-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: agno-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: agno-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: agno-feedstock step: merged --> Merged with a merge commit

### airflow-code-editor

<!-- feedstock: airflow-code-editor-feedstock role: refresh version: 8.3.2 build: 0 version_changed: true maintainers: rxm7706, xylar bot: update-grayskull v1: no -->
- version `8.3.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @xylar
- bot: update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/airflow-code-editor-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/airflow-code-editor-feedstock/tree/v1

- [ ] <!-- feedstock: airflow-code-editor-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: airflow-code-editor-feedstock step: merged --> Merged with a merge commit

### airflow-provider-great-expectations

<!-- feedstock: airflow-provider-great-expectations-feedstock role: refresh version: 1.0.0 build: 1 version_changed: false maintainers: rxm7706, xylar bot: update-grayskull v1: no -->
- version `1.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @xylar
- bot: update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/airflow-provider-great-expectations-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/airflow-provider-great-expectations-feedstock/tree/v1

- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: airflow-provider-great-expectations-feedstock step: merged --> Merged with a merge commit

### airflow-provider-xlsx

<!-- feedstock: airflow-provider-xlsx-feedstock role: refresh version: 1.0.1 build: 2 version_changed: false maintainers: rxm7706, xylar bot: automerge, update-all v1: no -->
- version `1.0.1`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @xylar
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/airflow-provider-xlsx-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/airflow-provider-xlsx-feedstock/tree/v1

- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: airflow-provider-xlsx-feedstock step: merged --> Merged with a merge commit

### alang

<!-- feedstock: alang-feedstock role: refresh version: 0.0.4 build: 1 version_changed: false maintainers: rxm7706, praeclarum bot: none v1: no -->
- version `0.0.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @praeclarum
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/alang-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/alang-feedstock/tree/v1

- [ ] <!-- feedstock: alang-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: alang-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: alang-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: alang-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: alang-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: alang-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: alang-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: alang-feedstock step: merged --> Merged with a merge commit

### anaconda-catalogs

<!-- feedstock: anaconda-catalogs-feedstock role: refresh version: 0.2.0 build: 2 version_changed: false maintainers: rxm7706, mattkram, millsks bot: none v1: no -->
- version `0.2.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mattkram, @millsks
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/anaconda-catalogs-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/anaconda-catalogs-feedstock/tree/v1

- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: anaconda-catalogs-feedstock step: merged --> Merged with a merge commit

### assemblyai

<!-- feedstock: assemblyai-feedstock role: refresh version: 1.10.15 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.10.15`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/assemblyai-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/assemblyai-feedstock/tree/v1

- [ ] <!-- feedstock: assemblyai-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: assemblyai-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: assemblyai-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: assemblyai-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: assemblyai-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: assemblyai-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: assemblyai-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: assemblyai-feedstock step: merged --> Merged with a merge commit

### avro

<!-- feedstock: avro-feedstock role: refresh version: 1.12.2 build: 1 version_changed: false maintainers: rxm7706, mariusvniekerk bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.12.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/avro-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/avro-feedstock/tree/v1

- [ ] <!-- feedstock: avro-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: avro-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: avro-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: avro-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: avro-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: avro-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: avro-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: avro-feedstock step: merged --> Merged with a merge commit

### azure-core-tracing-opentelemetry

<!-- feedstock: azure-core-tracing-opentelemetry-feedstock role: refresh version: 1.0.0b13 build: 1 version_changed: false maintainers: rxm7706, conda-forge/opentelemetry-api bot: none v1: no -->
- version `1.0.0b13`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/azure-core-tracing-opentelemetry-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/azure-core-tracing-opentelemetry-feedstock/tree/v1

- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: azure-core-tracing-opentelemetry-feedstock step: merged --> Merged with a merge commit

### azure-monitor-opentelemetry

<!-- feedstock: azure-monitor-opentelemetry-feedstock role: refresh version: 1.8.12 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.8.12`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/azure-monitor-opentelemetry-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/azure-monitor-opentelemetry-feedstock/tree/v1

- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: azure-monitor-opentelemetry-feedstock step: merged --> Merged with a merge commit

### azure-monitor-opentelemetry-exporter

<!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock role: refresh version: 1.0.0b61 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.0.0b61`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/azure-monitor-opentelemetry-exporter-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/azure-monitor-opentelemetry-exporter-feedstock/tree/v1

- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: azure-monitor-opentelemetry-exporter-feedstock step: merged --> Merged with a merge commit

### azure-storage-file-share

<!-- feedstock: azure-storage-file-share-feedstock role: refresh version: 12.27.1 build: 0 version_changed: true maintainers: rxm7706, davidbrochart, xylar bot: none v1: no -->
- version `12.27.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @davidbrochart, @xylar
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/azure-storage-file-share-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/azure-storage-file-share-feedstock/tree/v1

- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: azure-storage-file-share-feedstock step: merged --> Merged with a merge commit

### bandit

<!-- feedstock: bandit-feedstock role: refresh version: 1.9.4 build: 1 version_changed: false maintainers: rxm7706, jkornblum, dbast bot: automerge, update-grayskull v1: no -->
- version `1.9.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jkornblum, @dbast
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/bandit-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/bandit-feedstock/tree/v1

- [ ] <!-- feedstock: bandit-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: bandit-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: bandit-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: bandit-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: bandit-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: bandit-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: bandit-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: bandit-feedstock step: merged --> Merged with a merge commit

### basedmypy

<!-- feedstock: basedmypy-feedstock role: refresh version: 2.10.0 build: 1 version_changed: false maintainers: rxm7706, lucascolley bot: automerge v1: no -->
- version `2.10.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @lucascolley
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/basedmypy-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/basedmypy-feedstock/tree/v1

- [ ] <!-- feedstock: basedmypy-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: basedmypy-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: basedmypy-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: basedmypy-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: basedmypy-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: basedmypy-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: basedmypy-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: basedmypy-feedstock step: merged --> Merged with a merge commit

### behave

<!-- feedstock: behave-feedstock role: refresh version: 1.3.3 build: 0 version_changed: true maintainers: rxm7706, stuertz bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.3.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @stuertz
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/behave-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/behave-feedstock/tree/v1

- [ ] <!-- feedstock: behave-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: behave-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: behave-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: behave-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: behave-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: behave-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: behave-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: behave-feedstock step: merged --> Merged with a merge commit

### bentoml

<!-- feedstock: bentoml-feedstock role: refresh version: 1.4.40 build: 1 version_changed: false maintainers: rxm7706, sugatoray bot: automerge v1: no -->
- version `1.4.40`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @sugatoray
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/bentoml-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/bentoml-feedstock/tree/v1

- [ ] <!-- feedstock: bentoml-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: bentoml-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: bentoml-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: bentoml-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: bentoml-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: bentoml-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: bentoml-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: bentoml-feedstock step: merged --> Merged with a merge commit

### billiard

<!-- feedstock: billiard-feedstock role: refresh version: 4.3.2 build: 1 version_changed: false maintainers: rxm7706, kwilcox bot: automerge v1: no -->
- version `4.3.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @kwilcox
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/billiard-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/billiard-feedstock/tree/v1

- [ ] <!-- feedstock: billiard-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: billiard-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: billiard-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: billiard-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: billiard-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: billiard-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: billiard-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: billiard-feedstock step: merged --> Merged with a merge commit

### bmad-method

<!-- feedstock: bmad-method-feedstock role: refresh version: 7.2.1 build: 0 version_changed: true maintainers: rxm7706, killua156 bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `7.2.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/bmad-method-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/bmad-method-feedstock/tree/v1

- [ ] <!-- feedstock: bmad-method-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: bmad-method-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: bmad-method-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: bmad-method-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: bmad-method-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: bmad-method-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: bmad-method-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: bmad-method-feedstock step: merged --> Merged with a merge commit

### cachetools

<!-- feedstock: cachetools-feedstock role: refresh version: 8.0.5 build: 1 version_changed: false maintainers: rxm7706, maartenbreddels, marcelotrevisani bot: automerge, hint-all v1: no -->
- version `8.0.5`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @maartenbreddels, @marcelotrevisani
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/cachetools-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/cachetools-feedstock/tree/v1

- [ ] <!-- feedstock: cachetools-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: cachetools-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: cachetools-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: cachetools-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: cachetools-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: cachetools-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: cachetools-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: cachetools-feedstock step: merged --> Merged with a merge commit

### caveman-installer

<!-- feedstock: caveman-installer-feedstock role: refresh version: 5.1.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `5.1.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/caveman-installer-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/caveman-installer-feedstock/tree/v1

- [ ] <!-- feedstock: caveman-installer-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: caveman-installer-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: caveman-installer-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: caveman-installer-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: caveman-installer-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: caveman-installer-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: caveman-installer-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: caveman-installer-feedstock step: merged --> Merged with a merge commit

### cdxgen

<!-- feedstock: cdxgen-feedstock role: refresh version: 12.9.3 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `12.9.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/cdxgen-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/cdxgen-feedstock/tree/v1

- [ ] <!-- feedstock: cdxgen-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: cdxgen-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: cdxgen-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: cdxgen-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: cdxgen-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: cdxgen-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: cdxgen-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: cdxgen-feedstock step: merged --> Merged with a merge commit

### channels_redis

<!-- feedstock: channels_redis-feedstock role: refresh version: 4.3.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, hint-all v1: no -->
- version `4.3.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/channels_redis-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/channels_redis-feedstock/tree/v1

- [ ] <!-- feedstock: channels_redis-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: channels_redis-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: channels_redis-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: channels_redis-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: channels_redis-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: channels_redis-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: channels_redis-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: channels_redis-feedstock step: merged --> Merged with a merge commit

### click-repl

<!-- feedstock: click-repl-feedstock role: refresh version: 0.4.1 build: 0 version_changed: true maintainers: rxm7706, izahn, jsmolic bot: none v1: no -->
- version `0.4.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @izahn, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/click-repl-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/click-repl-feedstock/tree/v1

- [ ] <!-- feedstock: click-repl-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: click-repl-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: click-repl-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: click-repl-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: click-repl-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: click-repl-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: click-repl-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: click-repl-feedstock step: merged --> Merged with a merge commit

### clickclick

<!-- feedstock: clickclick-feedstock role: refresh version: 20.10.2 build: 2 version_changed: false maintainers: rxm7706, rvalieris bot: automerge, update-all v1: no -->
- version `20.10.2`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @rvalieris
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/clickclick-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/clickclick-feedstock/tree/v1

- [ ] <!-- feedstock: clickclick-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: clickclick-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: clickclick-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: clickclick-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: clickclick-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: clickclick-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: clickclick-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: clickclick-feedstock step: merged --> Merged with a merge commit

### codegraph

<!-- feedstock: codegraph-feedstock role: refresh version: 1.6.7 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.6.7`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/codegraph-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/codegraph-feedstock/tree/v1

- [ ] <!-- feedstock: codegraph-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: codegraph-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: codegraph-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: codegraph-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: codegraph-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: codegraph-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: codegraph-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: codegraph-feedstock step: merged --> Merged with a merge commit

### collectfast

<!-- feedstock: collectfast-feedstock role: refresh version: 2.2.0 build: 2 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all v1: no -->
- version `2.2.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/collectfast-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/collectfast-feedstock/tree/v1

- [ ] <!-- feedstock: collectfast-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: collectfast-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: collectfast-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: collectfast-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: collectfast-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: collectfast-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: collectfast-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: collectfast-feedstock step: merged --> Merged with a merge commit

### compress-pickle

<!-- feedstock: compress-pickle-feedstock role: refresh version: 2.1.0 build: 2 version_changed: false maintainers: rxm7706, cshaley bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: no -->
- version `2.1.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/compress-pickle-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/compress-pickle-feedstock/tree/v1

- [ ] <!-- feedstock: compress-pickle-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: compress-pickle-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: compress-pickle-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: compress-pickle-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: compress-pickle-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: compress-pickle-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: compress-pickle-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: compress-pickle-feedstock step: merged --> Merged with a merge commit

### confection

<!-- feedstock: confection-feedstock role: refresh version: 1.3.4 build: 0 version_changed: true maintainers: rxm7706, conda-forge/spacy bot: none v1: no -->
- version `1.3.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/spacy
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/confection-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/confection-feedstock/tree/v1

- [ ] <!-- feedstock: confection-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: confection-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: confection-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: confection-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: confection-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: confection-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: confection-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: confection-feedstock step: merged --> Merged with a merge commit

### contextvars

<!-- feedstock: contextvars-feedstock role: refresh version: 2.4 build: 2 version_changed: false maintainers: rxm7706, nicoddemus bot: none v1: no -->
- version `2.4`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @nicoddemus
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/contextvars-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/contextvars-feedstock/tree/v1

- [ ] <!-- feedstock: contextvars-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: contextvars-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: contextvars-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: contextvars-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: contextvars-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: contextvars-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: contextvars-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: contextvars-feedstock step: merged --> Merged with a merge commit

### cron-descriptor

<!-- feedstock: cron-descriptor-feedstock role: refresh version: 2.3.15 build: 0 version_changed: true maintainers: rxm7706, mariusvniekerk bot: automerge, update-grayskull v1: no -->
- version `2.3.15`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mariusvniekerk
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/cron-descriptor-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/cron-descriptor-feedstock/tree/v1

- [ ] <!-- feedstock: cron-descriptor-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: cron-descriptor-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: cron-descriptor-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: cron-descriptor-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: cron-descriptor-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: cron-descriptor-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: cron-descriptor-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: cron-descriptor-feedstock step: merged --> Merged with a merge commit

### cssselect2

<!-- feedstock: cssselect2-feedstock role: refresh version: 0.10.1 build: 1 version_changed: false maintainers: rxm7706, johanneskoester bot: none v1: no -->
- version `0.10.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @johanneskoester
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/cssselect2-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/cssselect2-feedstock/tree/v1

- [ ] <!-- feedstock: cssselect2-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: cssselect2-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: cssselect2-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: cssselect2-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: cssselect2-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: cssselect2-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: cssselect2-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: cssselect2-feedstock step: merged --> Merged with a merge commit

### culsans

<!-- feedstock: culsans-feedstock role: refresh version: 0.11.0 build: 1 version_changed: false maintainers: rxm7706, x42005e1f bot: none v1: no -->
- version `0.11.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @x42005e1f
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/culsans-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/culsans-feedstock/tree/v1

- [ ] <!-- feedstock: culsans-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: culsans-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: culsans-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: culsans-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: culsans-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: culsans-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: culsans-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: culsans-feedstock step: merged --> Merged with a merge commit

### dacite

<!-- feedstock: dacite-feedstock role: refresh version: 1.9.3 build: 0 version_changed: true maintainers: rxm7706, mands bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.9.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mands
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dacite-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dacite-feedstock/tree/v1

- [ ] <!-- feedstock: dacite-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dacite-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dacite-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dacite-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dacite-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dacite-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dacite-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dacite-feedstock step: merged --> Merged with a merge commit

### dash-ag-grid

<!-- feedstock: dash-ag-grid-feedstock role: refresh version: 35.3.0 build: 1 version_changed: false maintainers: rxm7706, JohanMabille bot: automerge, update-grayskull v1: no -->
- version `35.3.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @JohanMabille
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dash-ag-grid-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dash-ag-grid-feedstock/tree/v1

- [ ] <!-- feedstock: dash-ag-grid-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dash-ag-grid-feedstock step: merged --> Merged with a merge commit

### dataclasses-json

<!-- feedstock: dataclasses-json-feedstock role: refresh version: 0.6.7 build: 0 version_changed: true maintainers: rxm7706, oblute, rluria14, ndmaxar, mxr-conda bot: automerge v1: no -->
- version `0.6.7`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @oblute, @rluria14, @ndmaxar, @mxr-conda
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dataclasses-json-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dataclasses-json-feedstock/tree/v1

- [ ] <!-- feedstock: dataclasses-json-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dataclasses-json-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dataclasses-json-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dataclasses-json-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dataclasses-json-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dataclasses-json-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dataclasses-json-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dataclasses-json-feedstock step: merged --> Merged with a merge commit

### db-gpt

<!-- feedstock: db-gpt-feedstock role: refresh version: 0.8.3 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.8.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/db-gpt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/db-gpt-feedstock/tree/v1

- [ ] <!-- feedstock: db-gpt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: db-gpt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: db-gpt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: db-gpt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: db-gpt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: db-gpt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: db-gpt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: db-gpt-feedstock step: merged --> Merged with a merge commit

### dbt

<!-- feedstock: dbt-feedstock role: refresh version: 1.12.8 build: 0 version_changed: true maintainers: rxm7706, drewbanin, jthandy, maresb, thewchan, zaneselvans bot: update-grayskull v1: no -->
- version `1.12.8`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @drewbanin, @jthandy, @maresb, @thewchan, @zaneselvans
- bot: update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-feedstock step: merged --> Merged with a merge commit

### dbt-adapters

<!-- feedstock: dbt-adapters-feedstock role: refresh version: 1.25.0 build: 0 version_changed: true maintainers: rxm7706, conda-forge/dbt, thewchan bot: hint-grayskull v1: no -->
- version `1.25.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/dbt, @thewchan
- bot: hint-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-adapters-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-adapters-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-adapters-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-adapters-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-adapters-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-adapters-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-adapters-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-adapters-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-adapters-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-adapters-feedstock step: merged --> Merged with a merge commit

### dbt-bigquery

<!-- feedstock: dbt-bigquery-feedstock role: refresh version: 1.12.5 build: 0 version_changed: true maintainers: rxm7706, maresb, thewchan bot: automerge, update-grayskull v1: no -->
- version `1.12.5`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @maresb, @thewchan
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-bigquery-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-bigquery-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-bigquery-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-bigquery-feedstock step: merged --> Merged with a merge commit

### dbt-common

<!-- feedstock: dbt-common-feedstock role: refresh version: 1.39.0 build: 0 version_changed: true maintainers: rxm7706, zaneselvans, conda-forge/dbt bot: hint-grayskull v1: no -->
- version `1.39.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @zaneselvans, @conda-forge/dbt
- bot: hint-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-common-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-common-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-common-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-common-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-common-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-common-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-common-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-common-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-common-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-common-feedstock step: merged --> Merged with a merge commit

### dbt-postgres

<!-- feedstock: dbt-postgres-feedstock role: refresh version: 1.11.0 build: 1 version_changed: false maintainers: rxm7706, maresb bot: none v1: no -->
- version `1.11.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @maresb
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-postgres-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-postgres-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-postgres-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-postgres-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-postgres-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-postgres-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-postgres-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-postgres-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-postgres-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-postgres-feedstock step: merged --> Merged with a merge commit

### dbt-redshift

<!-- feedstock: dbt-redshift-feedstock role: refresh version: 1.11.2 build: 1 version_changed: false maintainers: rxm7706, maresb, thewchan bot: automerge, update-grayskull v1: no -->
- version `1.11.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @maresb, @thewchan
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-redshift-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-redshift-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-redshift-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-redshift-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-redshift-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-redshift-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-redshift-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-redshift-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-redshift-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-redshift-feedstock step: merged --> Merged with a merge commit

### dbt-snowflake

<!-- feedstock: dbt-snowflake-feedstock role: refresh version: 1.12.6 build: 0 version_changed: true maintainers: rxm7706, maresb, thewchan bot: automerge, update-grayskull v1: no -->
- version `1.12.6`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @maresb, @thewchan
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-snowflake-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-snowflake-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-snowflake-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-snowflake-feedstock step: merged --> Merged with a merge commit

### dbt-spark

<!-- feedstock: dbt-spark-feedstock role: refresh version: 1.11.1 build: 1 version_changed: false maintainers: rxm7706, monaldoj bot: automerge, update-grayskull v1: no -->
- version `1.11.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @monaldoj
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dbt-spark-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dbt-spark-feedstock/tree/v1

- [ ] <!-- feedstock: dbt-spark-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dbt-spark-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dbt-spark-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dbt-spark-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dbt-spark-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dbt-spark-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dbt-spark-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dbt-spark-feedstock step: merged --> Merged with a merge commit

### dice-ml

<!-- feedstock: dice-ml-feedstock role: refresh version: 0.12 build: 0 version_changed: true maintainers: rxm7706, janjagusch, bgalvao bot: automerge v1: no -->
- version `0.12`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @janjagusch, @bgalvao
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dice-ml-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dice-ml-feedstock/tree/v1

- [ ] <!-- feedstock: dice-ml-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dice-ml-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dice-ml-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dice-ml-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dice-ml-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dice-ml-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dice-ml-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dice-ml-feedstock step: merged --> Merged with a merge commit

### django-allauth

<!-- feedstock: django-allauth-feedstock role: refresh version: 65.23.1 build: 1 version_changed: false maintainers: rxm7706, jacksund, cshaley, sannykr bot: automerge v1: no -->
- version `65.23.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jacksund, @cshaley, @sannykr
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-allauth-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-allauth-feedstock/tree/v1

- [ ] <!-- feedstock: django-allauth-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-allauth-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-allauth-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-allauth-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-allauth-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-allauth-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-allauth-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-allauth-feedstock step: merged --> Merged with a merge commit

### django-anymail

<!-- feedstock: django-anymail-feedstock role: refresh version: 15.3 build: 1 version_changed: false maintainers: rxm7706, cshaley, elanqo, zaigner, millsks bot: automerge, hint-all v1: no -->
- version `15.3`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @elanqo, @zaigner, @millsks
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-anymail-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-anymail-feedstock/tree/v1

- [ ] <!-- feedstock: django-anymail-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-anymail-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-anymail-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-anymail-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-anymail-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-anymail-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-anymail-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-anymail-feedstock step: merged --> Merged with a merge commit

### django-appconf

<!-- feedstock: django-appconf-feedstock role: refresh version: 1.2.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.2.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-appconf-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-appconf-feedstock/tree/v1

- [ ] <!-- feedstock: django-appconf-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-appconf-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-appconf-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-appconf-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-appconf-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-appconf-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-appconf-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-appconf-feedstock step: merged --> Merged with a merge commit

### django-autocomplete-light

<!-- feedstock: django-autocomplete-light-feedstock role: refresh version: 5.0.0 build: 1 version_changed: false maintainers: rxm7706, maksdan bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `5.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @maksdan
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-autocomplete-light-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-autocomplete-light-feedstock/tree/v1

- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-autocomplete-light-feedstock step: merged --> Merged with a merge commit

### django-avatar

<!-- feedstock: django-avatar-feedstock role: refresh version: 10.0.0 build: 1 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `10.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-avatar-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-avatar-feedstock/tree/v1

- [ ] <!-- feedstock: django-avatar-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-avatar-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-avatar-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-avatar-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-avatar-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-avatar-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-avatar-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-avatar-feedstock step: merged --> Merged with a merge commit

### django-bakery

<!-- feedstock: django-bakery-feedstock role: refresh version: 0.14.0 build: 0 version_changed: true maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `0.14.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-bakery-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-bakery-feedstock/tree/v1

- [ ] <!-- feedstock: django-bakery-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-bakery-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-bakery-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-bakery-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-bakery-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-bakery-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-bakery-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-bakery-feedstock step: merged --> Merged with a merge commit

### django-bootstrap5

<!-- feedstock: django-bootstrap5-feedstock role: refresh version: 26.4 build: 0 version_changed: true maintainers: rxm7706, swainn bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `26.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @swainn
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-bootstrap5-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-bootstrap5-feedstock/tree/v1

- [ ] <!-- feedstock: django-bootstrap5-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-bootstrap5-feedstock step: merged --> Merged with a merge commit

### django-braces

<!-- feedstock: django-braces-feedstock role: refresh version: 1.17.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `1.17.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-braces-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-braces-feedstock/tree/v1

- [ ] <!-- feedstock: django-braces-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-braces-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-braces-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-braces-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-braces-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-braces-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-braces-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-braces-feedstock step: merged --> Merged with a merge commit

### django-cachalot

<!-- feedstock: django-cachalot-feedstock role: refresh version: 2.9.1 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `2.9.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-cachalot-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-cachalot-feedstock/tree/v1

- [ ] <!-- feedstock: django-cachalot-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-cachalot-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-cachalot-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-cachalot-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-cachalot-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-cachalot-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-cachalot-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-cachalot-feedstock step: merged --> Merged with a merge commit

### django-configurations

<!-- feedstock: django-configurations-feedstock role: refresh version: 2.5.1 build: 2 version_changed: false maintainers: rxm7706, cshaley, sannykr, millsks bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `2.5.1`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr, @millsks
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-configurations-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-configurations-feedstock/tree/v1

- [ ] <!-- feedstock: django-configurations-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-configurations-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-configurations-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-configurations-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-configurations-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-configurations-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-configurations-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-configurations-feedstock step: merged --> Merged with a merge commit

### django-cors-headers

<!-- feedstock: django-cors-headers-feedstock role: refresh version: 4.9.0 build: 1 version_changed: false maintainers: rxm7706, lsetiawan, timsnyder, MichelML bot: automerge, update-grayskull, check_solvable v1: no -->
- version `4.9.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @lsetiawan, @timsnyder, @MichelML
- bot: automerge, update-grayskull, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-cors-headers-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-cors-headers-feedstock/tree/v1

- [ ] <!-- feedstock: django-cors-headers-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-cors-headers-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-cors-headers-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-cors-headers-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-cors-headers-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-cors-headers-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-cors-headers-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-cors-headers-feedstock step: merged --> Merged with a merge commit

### django-countries

<!-- feedstock: django-countries-feedstock role: refresh version: 9.1.0 build: 1 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-grayskull v1: no -->
- version `9.1.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-countries-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-countries-feedstock/tree/v1

- [ ] <!-- feedstock: django-countries-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-countries-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-countries-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-countries-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-countries-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-countries-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-countries-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-countries-feedstock step: merged --> Merged with a merge commit

### django-environ

<!-- feedstock: django-environ-feedstock role: refresh version: 0.14.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, millsks, elanqo, zaigner bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.14.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @millsks, @elanqo, @zaigner
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-environ-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-environ-feedstock/tree/v1

- [ ] <!-- feedstock: django-environ-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-environ-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-environ-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-environ-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-environ-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-environ-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-environ-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-environ-feedstock step: merged --> Merged with a merge commit

### django-filer

<!-- feedstock: django-filer-feedstock role: refresh version: 3.6.0 build: 1 version_changed: false maintainers: rxm7706, darynwhite, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `3.6.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @darynwhite, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-filer-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-filer-feedstock/tree/v1

- [ ] <!-- feedstock: django-filer-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-filer-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-filer-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-filer-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-filer-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-filer-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-filer-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-filer-feedstock step: merged --> Merged with a merge commit

### django-followit

<!-- feedstock: django-followit-feedstock role: refresh version: 0.7.0 build: 1 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge v1: no -->
- version `0.7.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-followit-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-followit-feedstock/tree/v1

- [ ] <!-- feedstock: django-followit-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-followit-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-followit-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-followit-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-followit-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-followit-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-followit-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-followit-feedstock step: merged --> Merged with a merge commit

### django-foundation-formtags

<!-- feedstock: django-foundation-formtags-feedstock role: refresh version: 0.1.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.1.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-foundation-formtags-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-foundation-formtags-feedstock/tree/v1

- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-foundation-formtags-feedstock step: merged --> Merged with a merge commit

### django-fsm

<!-- feedstock: django-fsm-feedstock role: refresh version: 5.0.2 build: 0 version_changed: true maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `5.0.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-fsm-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-fsm-feedstock/tree/v1

- [ ] <!-- feedstock: django-fsm-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-fsm-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-fsm-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-fsm-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-fsm-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-fsm-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-fsm-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-fsm-feedstock step: merged --> Merged with a merge commit

### django-fsm-admin

<!-- feedstock: django-fsm-admin-feedstock role: refresh version: 1.2.5 build: 3 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-all v1: no -->
- version `1.2.5`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-fsm-admin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-fsm-admin-feedstock/tree/v1

- [ ] <!-- feedstock: django-fsm-admin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-fsm-admin-feedstock step: merged --> Merged with a merge commit

### django-fsm-log

<!-- feedstock: django-fsm-log-feedstock role: refresh version: 6.0.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-all v1: no -->
- version `6.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-fsm-log-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-fsm-log-feedstock/tree/v1

- [ ] <!-- feedstock: django-fsm-log-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-fsm-log-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-fsm-log-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-fsm-log-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-fsm-log-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-fsm-log-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-fsm-log-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-fsm-log-feedstock step: merged --> Merged with a merge commit

### django-grpc

<!-- feedstock: django-grpc-feedstock role: refresh version: 1.2.21 build: 1 version_changed: false maintainers: rxm7706, pb01ka bot: automerge, update-all v1: no -->
- version `1.2.21`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-grpc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-grpc-feedstock/tree/v1

- [ ] <!-- feedstock: django-grpc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-grpc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-grpc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-grpc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-grpc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-grpc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-grpc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-grpc-feedstock step: merged --> Merged with a merge commit

### django-health-check

<!-- feedstock: django-health-check-feedstock role: refresh version: 4.11.4 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `4.11.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-health-check-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-health-check-feedstock/tree/v1

- [ ] <!-- feedstock: django-health-check-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-health-check-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-health-check-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-health-check-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-health-check-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-health-check-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-health-check-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-health-check-feedstock step: merged --> Merged with a merge commit

### django-jinja

<!-- feedstock: django-jinja-feedstock role: refresh version: 2.11.0 build: 2 version_changed: false maintainers: rxm7706, mxr-conda, Admax18 bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `2.11.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda, @Admax18
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-jinja-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-jinja-feedstock/tree/v1

- [ ] <!-- feedstock: django-jinja-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-jinja-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-jinja-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-jinja-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-jinja-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-jinja-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-jinja-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-jinja-feedstock step: merged --> Merged with a merge commit

### django-jsonstore

<!-- feedstock: django-jsonstore-feedstock role: refresh version: 26.11.0 build: 0 version_changed: true maintainers: rxm7706, cshaley bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `26.11.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-jsonstore-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-jsonstore-feedstock/tree/v1

- [ ] <!-- feedstock: django-jsonstore-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-jsonstore-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-jsonstore-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-jsonstore-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-jsonstore-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-jsonstore-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-jsonstore-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-jsonstore-feedstock step: merged --> Merged with a merge commit

### django-keyedcache3

<!-- feedstock: django-keyedcache3-feedstock role: refresh version: 1.5.4 build: 4 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.5.4`
- build number `4`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-keyedcache3-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-keyedcache3-feedstock/tree/v1

- [ ] <!-- feedstock: django-keyedcache3-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-keyedcache3-feedstock step: merged --> Merged with a merge commit

### django-libsass

<!-- feedstock: django-libsass-feedstock role: refresh version: 0.9 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr, pb01ka bot: none v1: no -->
- version `0.9`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-libsass-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-libsass-feedstock/tree/v1

- [ ] <!-- feedstock: django-libsass-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-libsass-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-libsass-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-libsass-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-libsass-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-libsass-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-libsass-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-libsass-feedstock step: merged --> Merged with a merge commit

### django-livesettings3

<!-- feedstock: django-livesettings3-feedstock role: refresh version: 1.7.0 build: 1 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-grayskull v1: no -->
- version `1.7.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-livesettings3-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-livesettings3-feedstock/tree/v1

- [ ] <!-- feedstock: django-livesettings3-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-livesettings3-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-livesettings3-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-livesettings3-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-livesettings3-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-livesettings3-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-livesettings3-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-livesettings3-feedstock step: merged --> Merged with a merge commit

### django-material

<!-- feedstock: django-material-feedstock role: refresh version: 1.12.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: none v1: no -->
- version `1.12.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-material-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-material-feedstock/tree/v1

- [ ] <!-- feedstock: django-material-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-material-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-material-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-material-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-material-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-material-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-material-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-material-feedstock step: merged --> Merged with a merge commit

### django-model-utils

<!-- feedstock: django-model-utils-feedstock role: refresh version: 5.0.0 build: 3 version_changed: false maintainers: rxm7706, cshaley, millsks, elanqo, zaigner bot: automerge v1: no -->
- version `5.0.0`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @millsks, @elanqo, @zaigner
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-model-utils-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-model-utils-feedstock/tree/v1

- [ ] <!-- feedstock: django-model-utils-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-model-utils-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-model-utils-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-model-utils-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-model-utils-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-model-utils-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-model-utils-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-model-utils-feedstock step: merged --> Merged with a merge commit

### django-modelcluster

<!-- feedstock: django-modelcluster-feedstock role: refresh version: 6.5.1 build: 0 version_changed: true maintainers: rxm7706, cshaley, darynwhite, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `6.5.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @darynwhite, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-modelcluster-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-modelcluster-feedstock/tree/v1

- [ ] <!-- feedstock: django-modelcluster-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-modelcluster-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-modelcluster-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-modelcluster-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-modelcluster-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-modelcluster-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-modelcluster-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-modelcluster-feedstock step: merged --> Merged with a merge commit

### django-mptt

<!-- feedstock: django-mptt-feedstock role: refresh version: 0.22.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr, MichelML bot: automerge v1: no -->
- version `0.22.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr, @MichelML
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-mptt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-mptt-feedstock/tree/v1

- [ ] <!-- feedstock: django-mptt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-mptt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-mptt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-mptt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-mptt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-mptt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-mptt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-mptt-feedstock step: merged --> Merged with a merge commit

### django-mptt-admin

<!-- feedstock: django-mptt-admin-feedstock role: refresh version: 3.1.2 build: 0 version_changed: true maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `3.1.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-mptt-admin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-mptt-admin-feedstock/tree/v1

- [ ] <!-- feedstock: django-mptt-admin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-mptt-admin-feedstock step: merged --> Merged with a merge commit

### django-picklefield

<!-- feedstock: django-picklefield-feedstock role: refresh version: 3.4.0 build: 1 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `3.4.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-picklefield-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-picklefield-feedstock/tree/v1

- [ ] <!-- feedstock: django-picklefield-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-picklefield-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-picklefield-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-picklefield-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-picklefield-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-picklefield-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-picklefield-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-picklefield-feedstock step: merged --> Merged with a merge commit

### django-redis

<!-- feedstock: django-redis-feedstock role: refresh version: 7.0.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, millsks, elanqo, zaigner, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `7.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @millsks, @elanqo, @zaigner, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-redis-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-redis-feedstock/tree/v1

- [ ] <!-- feedstock: django-redis-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-redis-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-redis-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-redis-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-redis-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-redis-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-redis-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-redis-feedstock step: merged --> Merged with a merge commit

### django-reversion

<!-- feedstock: django-reversion-feedstock role: refresh version: 6.5.2 build: 1 version_changed: false maintainers: rxm7706, elanqo, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `6.5.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @elanqo, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-reversion-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-reversion-feedstock/tree/v1

- [ ] <!-- feedstock: django-reversion-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-reversion-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-reversion-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-reversion-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-reversion-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-reversion-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-reversion-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-reversion-feedstock step: merged --> Merged with a merge commit

### django-robots

<!-- feedstock: django-robots-feedstock role: refresh version: 7.0 build: 0 version_changed: true maintainers: rxm7706, mxr-conda bot: automerge, update-all v1: no -->
- version `7.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-robots-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-robots-feedstock/tree/v1

- [ ] <!-- feedstock: django-robots-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-robots-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-robots-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-robots-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-robots-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-robots-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-robots-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-robots-feedstock step: merged --> Merged with a merge commit

### django-silk

<!-- feedstock: django-silk-feedstock role: refresh version: 5.6.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-grayskull v1: no -->
- version `5.6.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-silk-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-silk-feedstock/tree/v1

- [ ] <!-- feedstock: django-silk-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-silk-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-silk-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-silk-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-silk-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-silk-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-silk-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-silk-feedstock step: merged --> Merged with a merge commit

### django-simple-history

<!-- feedstock: django-simple-history-feedstock role: refresh version: 3.13.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `3.13.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-simple-history-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-simple-history-feedstock/tree/v1

- [ ] <!-- feedstock: django-simple-history-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-simple-history-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-simple-history-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-simple-history-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-simple-history-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-simple-history-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-simple-history-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-simple-history-feedstock step: merged --> Merged with a merge commit

### django-storages

<!-- feedstock: django-storages-feedstock role: refresh version: 1.14.6 build: 1 version_changed: false maintainers: rxm7706, BastianZim, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `1.14.6`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @BastianZim, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-storages-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-storages-feedstock/tree/v1

- [ ] <!-- feedstock: django-storages-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-storages-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-storages-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-storages-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-storages-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-storages-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-storages-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-storages-feedstock step: merged --> Merged with a merge commit

### django-test-plus

<!-- feedstock: django-test-plus-feedstock role: refresh version: 2.7.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all v1: no -->
- version `2.7.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-test-plus-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-test-plus-feedstock/tree/v1

- [ ] <!-- feedstock: django-test-plus-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-test-plus-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-test-plus-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-test-plus-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-test-plus-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-test-plus-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-test-plus-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-test-plus-feedstock step: merged --> Merged with a merge commit

### django-viewflow

<!-- feedstock: django-viewflow-feedstock role: refresh version: 2.5.0 build: 0 version_changed: true maintainers: rxm7706, cshaley, millsks bot: automerge, update-grayskull v1: no -->
- version `2.5.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @millsks
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-viewflow-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-viewflow-feedstock/tree/v1

- [ ] <!-- feedstock: django-viewflow-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-viewflow-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-viewflow-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-viewflow-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-viewflow-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-viewflow-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-viewflow-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-viewflow-feedstock step: merged --> Merged with a merge commit

### django-webpack-loader

<!-- feedstock: django-webpack-loader-feedstock role: refresh version: 3.2.4 build: 1 version_changed: false maintainers: rxm7706, mxr-conda, rluria14, oblute bot: automerge, update-all v1: no -->
- version `3.2.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda, @rluria14, @oblute
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django-webpack-loader-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django-webpack-loader-feedstock/tree/v1

- [ ] <!-- feedstock: django-webpack-loader-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django-webpack-loader-feedstock step: merged --> Merged with a merge commit

### django_compressor

<!-- feedstock: django_compressor-feedstock role: refresh version: 4.7.0 build: 0 version_changed: true maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `4.7.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django_compressor-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django_compressor-feedstock/tree/v1

- [ ] <!-- feedstock: django_compressor-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django_compressor-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django_compressor-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django_compressor-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django_compressor-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django_compressor-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django_compressor-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django_compressor-feedstock step: merged --> Merged with a merge commit

### django_coverage_plugin

<!-- feedstock: django_coverage_plugin-feedstock role: refresh version: 3.2.2 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-grayskull v1: no -->
- version `3.2.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/django_coverage_plugin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/django_coverage_plugin-feedstock/tree/v1

- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: django_coverage_plugin-feedstock step: merged --> Merged with a merge commit

### djangorestframework-filters

<!-- feedstock: djangorestframework-filters-feedstock role: refresh version: 1.0.0.dev2 build: 3 version_changed: false maintainers: rxm7706, mxr-conda bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.0.0.dev2`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/djangorestframework-filters-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/djangorestframework-filters-feedstock/tree/v1

- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: djangorestframework-filters-feedstock step: merged --> Merged with a merge commit

### djangorestframework-jsonapi

<!-- feedstock: djangorestframework-jsonapi-feedstock role: refresh version: 9.0.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: none v1: no -->
- version `9.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/djangorestframework-jsonapi-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/djangorestframework-jsonapi-feedstock/tree/v1

- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: djangorestframework-jsonapi-feedstock step: merged --> Merged with a merge commit

### dlt

<!-- feedstock: dlt-feedstock role: refresh version: 1.33.0 build: 0 version_changed: true maintainers: rxm7706, rudolfix, sultaniman bot: automerge, hint-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.33.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @rudolfix, @sultaniman
- bot: automerge, hint-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dlt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dlt-feedstock/tree/v1

- [ ] <!-- feedstock: dlt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dlt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dlt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dlt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dlt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dlt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dlt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dlt-feedstock step: merged --> Merged with a merge commit

### docstring_parser_fork

<!-- feedstock: docstring_parser_fork-feedstock role: refresh version: 0.0.16 build: 1 version_changed: false maintainers: rxm7706, pb01ka bot: automerge, update-grayskull v1: no -->
- version `0.0.16`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/docstring_parser_fork-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/docstring_parser_fork-feedstock/tree/v1

- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: docstring_parser_fork-feedstock step: merged --> Merged with a merge commit

### docx2txt

<!-- feedstock: docx2txt-feedstock role: refresh version: 0.10 build: 1 version_changed: false maintainers: rxm7706, pmlandwehr, nikicc bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.10`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pmlandwehr, @nikicc
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/docx2txt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/docx2txt-feedstock/tree/v1

- [ ] <!-- feedstock: docx2txt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: docx2txt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: docx2txt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: docx2txt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: docx2txt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: docx2txt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: docx2txt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: docx2txt-feedstock step: merged --> Merged with a merge commit

### dpd_components

<!-- feedstock: dpd_components-feedstock role: refresh version: 0.2.0 build: 1 version_changed: false maintainers: rxm7706, karthick1304 bot: automerge, update-grayskull v1: no -->
- version `0.2.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @karthick1304
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dpd_components-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dpd_components-feedstock/tree/v1

- [ ] <!-- feedstock: dpd_components-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dpd_components-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dpd_components-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dpd_components-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dpd_components-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dpd_components-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dpd_components-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dpd_components-feedstock step: merged --> Merged with a merge commit

### draftjs_exporter

<!-- feedstock: draftjs_exporter-feedstock role: refresh version: 7.3.1 build: 0 version_changed: true maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `7.3.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/draftjs_exporter-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/draftjs_exporter-feedstock/tree/v1

- [ ] <!-- feedstock: draftjs_exporter-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: draftjs_exporter-feedstock step: merged --> Merged with a merge commit

### drf-spectacular

<!-- feedstock: drf-spectacular-feedstock role: refresh version: 0.30.0 build: 1 version_changed: false maintainers: rxm7706, MichelML bot: automerge v1: no -->
- version `0.30.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @MichelML
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/drf-spectacular-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/drf-spectacular-feedstock/tree/v1

- [ ] <!-- feedstock: drf-spectacular-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: drf-spectacular-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: drf-spectacular-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: drf-spectacular-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: drf-spectacular-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: drf-spectacular-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: drf-spectacular-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: drf-spectacular-feedstock step: merged --> Merged with a merge commit

### drf-spectacular-sidecar

<!-- feedstock: drf-spectacular-sidecar-feedstock role: refresh version: 2026.10.1 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-all v1: no -->
- version `2026.10.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/drf-spectacular-sidecar-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/drf-spectacular-sidecar-feedstock/tree/v1

- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: drf-spectacular-sidecar-feedstock step: merged --> Merged with a merge commit

### dsnparse

<!-- feedstock: dsnparse-feedstock role: refresh version: 0.4.0 build: 0 version_changed: true maintainers: rxm7706, astrojuanlu bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.4.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @astrojuanlu
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/dsnparse-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/dsnparse-feedstock/tree/v1

- [ ] <!-- feedstock: dsnparse-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: dsnparse-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: dsnparse-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: dsnparse-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: dsnparse-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: dsnparse-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: dsnparse-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: dsnparse-feedstock step: merged --> Merged with a merge commit

### easy-thumbnails

<!-- feedstock: easy-thumbnails-feedstock role: refresh version: 2.10.1 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `2.10.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/easy-thumbnails-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/easy-thumbnails-feedstock/tree/v1

- [ ] <!-- feedstock: easy-thumbnails-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: easy-thumbnails-feedstock step: merged --> Merged with a merge commit

### ebcdic-parser

<!-- feedstock: ebcdic-parser-feedstock role: refresh version: 3.4.0 build: 2 version_changed: false maintainers: rxm7706, larandvit bot: automerge, update-grayskull v1: no -->
- version `3.4.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @larandvit
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/ebcdic-parser-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/ebcdic-parser-feedstock/tree/v1

- [ ] <!-- feedstock: ebcdic-parser-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: ebcdic-parser-feedstock step: merged --> Merged with a merge commit

### fastmcp

<!-- feedstock: fastmcp-feedstock role: refresh version: 4.2.9 build: 0 version_changed: true maintainers: rxm7706, dbast, moritzwilksch bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `4.2.9`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @dbast, @moritzwilksch
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/fastmcp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/fastmcp-feedstock/tree/v1

- [ ] <!-- feedstock: fastmcp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: fastmcp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: fastmcp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: fastmcp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: fastmcp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: fastmcp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: fastmcp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: fastmcp-feedstock step: merged --> Merged with a merge commit

### google-cloud-iam

<!-- feedstock: google-cloud-iam-feedstock role: refresh version: 2.27.0 build: 1 version_changed: false maintainers: rxm7706, parthea bot: automerge, update-grayskull v1: no -->
- version `2.27.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @parthea
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/google-cloud-iam-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/google-cloud-iam-feedstock/tree/v1

- [ ] <!-- feedstock: google-cloud-iam-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: google-cloud-iam-feedstock step: merged --> Merged with a merge commit

### gotenberg-client

<!-- feedstock: gotenberg-client-feedstock role: refresh version: 1.2.0 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `1.2.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/gotenberg-client-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/gotenberg-client-feedstock/tree/v1

- [ ] <!-- feedstock: gotenberg-client-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: gotenberg-client-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: gotenberg-client-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: gotenberg-client-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: gotenberg-client-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: gotenberg-client-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: gotenberg-client-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: gotenberg-client-feedstock step: merged --> Merged with a merge commit

### gprof2dot

<!-- feedstock: gprof2dot-feedstock role: refresh version: 2026.12.5 build: 1 version_changed: false maintainers: rxm7706, pmgrafe bot: none v1: no -->
- version `2026.12.5`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pmgrafe
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/gprof2dot-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/gprof2dot-feedstock/tree/v1

- [ ] <!-- feedstock: gprof2dot-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: gprof2dot-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: gprof2dot-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: gprof2dot-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: gprof2dot-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: gprof2dot-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: gprof2dot-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: gprof2dot-feedstock step: merged --> Merged with a merge commit

### grafana-client

<!-- feedstock: grafana-client-feedstock role: refresh version: 5.1.4 build: 1 version_changed: false maintainers: rxm7706, marie59 bot: automerge, update-all v1: no -->
- version `5.1.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @marie59
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/grafana-client-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/grafana-client-feedstock/tree/v1

- [ ] <!-- feedstock: grafana-client-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: grafana-client-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: grafana-client-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: grafana-client-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: grafana-client-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: grafana-client-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: grafana-client-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: grafana-client-feedstock step: merged --> Merged with a merge commit

### graphene-django

<!-- feedstock: graphene-django-feedstock role: refresh version: 3.2.3 build: 1 version_changed: false maintainers: rxm7706, KingDarBoja bot: automerge, update-all v1: no -->
- version `3.2.3`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @KingDarBoja
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/graphene-django-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/graphene-django-feedstock/tree/v1

- [ ] <!-- feedstock: graphene-django-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: graphene-django-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: graphene-django-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: graphene-django-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: graphene-django-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: graphene-django-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: graphene-django-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: graphene-django-feedstock step: merged --> Merged with a merge commit

### graphifyy

<!-- feedstock: graphifyy-feedstock role: refresh version: 0.9.129 build: 0 version_changed: true maintainers: rxm7706, killua156 bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.9.129`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/graphifyy-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/graphifyy-feedstock/tree/v1

- [ ] <!-- feedstock: graphifyy-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: graphifyy-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: graphifyy-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: graphifyy-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: graphifyy-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: graphifyy-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: graphifyy-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: graphifyy-feedstock step: merged --> Merged with a merge commit

### grimp

<!-- feedstock: grimp-feedstock role: refresh version: 3.20 build: 0 version_changed: true maintainers: rxm7706, cshaley, peterbygrave bot: automerge, hint-all v1: no -->
- version `3.20`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @peterbygrave
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/grimp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/grimp-feedstock/tree/v1

- [ ] <!-- feedstock: grimp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: grimp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: grimp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: grimp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: grimp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: grimp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: grimp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: grimp-feedstock step: merged --> Merged with a merge commit

### headroom-ai

<!-- feedstock: headroom-ai-feedstock role: refresh version: 0.46.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka, soapy1 bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.46.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka, @soapy1
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/headroom-ai-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/headroom-ai-feedstock/tree/v1

- [ ] <!-- feedstock: headroom-ai-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: headroom-ai-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: headroom-ai-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: headroom-ai-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: headroom-ai-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: headroom-ai-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: headroom-ai-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: headroom-ai-feedstock step: merged --> Merged with a merge commit

### hurry.filesize

<!-- feedstock: hurry.filesize-feedstock role: refresh version: 0.9 build: 3 version_changed: false maintainers: rxm7706, iamthebot, raivivek bot: none v1: no -->
- version `0.9`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @iamthebot, @raivivek
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/hurry.filesize-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/hurry.filesize-feedstock/tree/v1

- [ ] <!-- feedstock: hurry.filesize-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: hurry.filesize-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: hurry.filesize-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: hurry.filesize-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: hurry.filesize-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: hurry.filesize-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: hurry.filesize-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: hurry.filesize-feedstock step: merged --> Merged with a merge commit

### import-linter

<!-- feedstock: import-linter-feedstock role: refresh version: 2.17 build: 1 version_changed: false maintainers: rxm7706, millsks, cshaley bot: automerge, update-all v1: no -->
- version `2.17`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @millsks, @cshaley
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/import-linter-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/import-linter-feedstock/tree/v1

- [ ] <!-- feedstock: import-linter-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: import-linter-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: import-linter-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: import-linter-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: import-linter-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: import-linter-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: import-linter-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: import-linter-feedstock step: merged --> Merged with a merge commit

### jhub-apps

<!-- feedstock: jhub-apps-feedstock role: refresh version: 2026.11.1 build: 0 version_changed: true maintainers: rxm7706, aktech, dcmcand, costrouc bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `2026.11.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @aktech, @dcmcand, @costrouc
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/jhub-apps-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/jhub-apps-feedstock/tree/v1

- [ ] <!-- feedstock: jhub-apps-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: jhub-apps-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: jhub-apps-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: jhub-apps-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: jhub-apps-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: jhub-apps-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: jhub-apps-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: jhub-apps-feedstock step: merged --> Merged with a merge commit

### kanaries-track

<!-- feedstock: kanaries-track-feedstock role: refresh version: 0.0.5 build: 2 version_changed: false maintainers: rxm7706, longxiaofei bot: none v1: no -->
- version `0.0.5`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @longxiaofei
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kanaries-track-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kanaries-track-feedstock/tree/v1

- [ ] <!-- feedstock: kanaries-track-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kanaries-track-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kanaries-track-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kanaries-track-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kanaries-track-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kanaries-track-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kanaries-track-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kanaries-track-feedstock step: merged --> Merged with a merge commit

### kedro-airflow

<!-- feedstock: kedro-airflow-feedstock role: refresh version: 0.11.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, millsks, elanqo, zaigner bot: automerge, hint-all v1: no -->
- version `0.11.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @millsks, @elanqo, @zaigner
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-airflow-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-airflow-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-airflow-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-airflow-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-airflow-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-airflow-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-airflow-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-airflow-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-airflow-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-airflow-feedstock step: merged --> Merged with a merge commit

### kedro-dagster

<!-- feedstock: kedro-dagster-feedstock role: refresh version: 0.8.1 build: 0 version_changed: true maintainers: rxm7706, gtauzin bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.8.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @gtauzin
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-dagster-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-dagster-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-dagster-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-dagster-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-dagster-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-dagster-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-dagster-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-dagster-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-dagster-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-dagster-feedstock step: merged --> Merged with a merge commit

### kedro-pack

<!-- feedstock: kedro-pack-feedstock role: refresh version: 0.18.12.1 build: 2 version_changed: false maintainers: rxm7706, elanqo, cshaley, zaigner, millsks bot: none v1: no -->
- version `0.18.12.1`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @elanqo, @cshaley, @zaigner, @millsks
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-pack-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-pack-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-pack-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-pack-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-pack-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-pack-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-pack-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-pack-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-pack-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-pack-feedstock step: merged --> Merged with a merge commit

### kedro-telemetry

<!-- feedstock: kedro-telemetry-feedstock role: refresh version: 0.9.0 build: 0 version_changed: true maintainers: rxm7706, zaigner bot: none v1: no -->
- version `0.9.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @zaigner
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-telemetry-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-telemetry-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-telemetry-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-telemetry-feedstock step: merged --> Merged with a merge commit

### kedro-vertexai

<!-- feedstock: kedro-vertexai-feedstock role: refresh version: 1.0.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, zaigner, millsks bot: automerge, hint-all v1: no -->
- version `1.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @zaigner, @millsks
- bot: automerge, hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-vertexai-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-vertexai-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-vertexai-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-vertexai-feedstock step: merged --> Merged with a merge commit

### kedro-viz

<!-- feedstock: kedro-viz-feedstock role: refresh version: 12.6.0 build: 0 version_changed: true maintainers: rxm7706, cshaley, millsks, zaigner, elanqo bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `12.6.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @millsks, @zaigner, @elanqo
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/kedro-viz-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/kedro-viz-feedstock/tree/v1

- [ ] <!-- feedstock: kedro-viz-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: kedro-viz-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: kedro-viz-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: kedro-viz-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: kedro-viz-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: kedro-viz-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: kedro-viz-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: kedro-viz-feedstock step: merged --> Merged with a merge commit

### langchain-litellm

<!-- feedstock: langchain-litellm-feedstock role: refresh version: 0.12.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.12.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langchain-litellm-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langchain-litellm-feedstock/tree/v1

- [ ] <!-- feedstock: langchain-litellm-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langchain-litellm-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langchain-litellm-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langchain-litellm-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langchain-litellm-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langchain-litellm-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langchain-litellm-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langchain-litellm-feedstock step: merged --> Merged with a merge commit

### langchain-milvus

<!-- feedstock: langchain-milvus-feedstock role: refresh version: 0.4.0 build: 1 version_changed: false maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.4.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langchain-milvus-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langchain-milvus-feedstock/tree/v1

- [ ] <!-- feedstock: langchain-milvus-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langchain-milvus-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langchain-milvus-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langchain-milvus-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langchain-milvus-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langchain-milvus-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langchain-milvus-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langchain-milvus-feedstock step: merged --> Merged with a merge commit

### langchain-unstructured

<!-- feedstock: langchain-unstructured-feedstock role: refresh version: 1.0.1 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `1.0.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langchain-unstructured-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langchain-unstructured-feedstock/tree/v1

- [ ] <!-- feedstock: langchain-unstructured-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langchain-unstructured-feedstock step: merged --> Merged with a merge commit

### langflow

<!-- feedstock: langflow-feedstock role: refresh version: 1.14.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.14.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langflow-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langflow-feedstock/tree/v1

- [ ] <!-- feedstock: langflow-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langflow-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langflow-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langflow-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langflow-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langflow-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langflow-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langflow-feedstock step: merged --> Merged with a merge commit

### langgraph-api

<!-- feedstock: langgraph-api-feedstock role: refresh version: 0.19.4 build: 0 version_changed: true maintainers: rxm7706, pb01ka, soapy1 bot: none v1: no -->
- version `0.19.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka, @soapy1
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langgraph-api-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langgraph-api-feedstock/tree/v1

- [ ] <!-- feedstock: langgraph-api-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langgraph-api-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langgraph-api-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langgraph-api-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langgraph-api-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langgraph-api-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langgraph-api-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langgraph-api-feedstock step: merged --> Merged with a merge commit

### langgraph-runtime-inmem

<!-- feedstock: langgraph-runtime-inmem-feedstock role: refresh version: 0.39.0 build: 0 version_changed: true maintainers: rxm7706, soapy1 bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.39.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @soapy1
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/langgraph-runtime-inmem-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/langgraph-runtime-inmem-feedstock/tree/v1

- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: langgraph-runtime-inmem-feedstock step: merged --> Merged with a merge commit

### llm

<!-- feedstock: llm-feedstock role: refresh version: 0.38 build: 0 version_changed: true maintainers: rxm7706, pavelzw bot: automerge, update-grayskull v1: no -->
- version `0.38`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pavelzw
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/llm-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/llm-feedstock/tree/v1

- [ ] <!-- feedstock: llm-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: llm-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: llm-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: llm-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: llm-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: llm-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: llm-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: llm-feedstock step: merged --> Merged with a merge commit

### markov_draftjs

<!-- feedstock: markov_draftjs-feedstock role: refresh version: 2.0.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all v1: no -->
- version `2.0.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/markov_draftjs-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/markov_draftjs-feedstock/tree/v1

- [ ] <!-- feedstock: markov_draftjs-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: markov_draftjs-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: markov_draftjs-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: markov_draftjs-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: markov_draftjs-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: markov_draftjs-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: markov_draftjs-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: markov_draftjs-feedstock step: merged --> Merged with a merge commit

### milvus-lite

<!-- feedstock: milvus-lite-feedstock role: refresh version: 3.2.2 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `3.2.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/milvus-lite-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/milvus-lite-feedstock/tree/v1

- [ ] <!-- feedstock: milvus-lite-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: milvus-lite-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: milvus-lite-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: milvus-lite-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: milvus-lite-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: milvus-lite-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: milvus-lite-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: milvus-lite-feedstock step: merged --> Merged with a merge commit

### minio

<!-- feedstock: minio-feedstock role: refresh version: 7.2.20 build: 1 version_changed: false maintainers: rxm7706, guzman-raphael bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `7.2.20`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @guzman-raphael
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/minio-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/minio-feedstock/tree/v1

- [ ] <!-- feedstock: minio-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: minio-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: minio-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: minio-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: minio-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: minio-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: minio-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: minio-feedstock step: merged --> Merged with a merge commit

### modelsearch

<!-- feedstock: modelsearch-feedstock role: refresh version: 1.3.2 build: 0 version_changed: true maintainers: rxm7706, darynwhite bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.3.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @darynwhite
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/modelsearch-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/modelsearch-feedstock/tree/v1

- [ ] <!-- feedstock: modelsearch-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: modelsearch-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: modelsearch-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: modelsearch-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: modelsearch-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: modelsearch-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: modelsearch-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: modelsearch-feedstock step: merged --> Merged with a merge commit

### nbqa

<!-- feedstock: nbqa-feedstock role: refresh version: 1.10.0 build: 0 version_changed: true maintainers: rxm7706, s-weigand, MarcoGorelli, girip11, jsmolic bot: none v1: no -->
- version `1.10.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @s-weigand, @MarcoGorelli, @girip11, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/nbqa-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/nbqa-feedstock/tree/v1

- [ ] <!-- feedstock: nbqa-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: nbqa-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: nbqa-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: nbqa-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: nbqa-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: nbqa-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: nbqa-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: nbqa-feedstock step: merged --> Merged with a merge commit

### nebari-frames

<!-- feedstock: nebari-frames-feedstock role: refresh version: 0.1.8 build: 0 version_changed: true maintainers: rxm7706, killua156 bot: none v1: no -->
- version `0.1.8`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/nebari-frames-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/nebari-frames-feedstock/tree/v1

- [ ] <!-- feedstock: nebari-frames-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: nebari-frames-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: nebari-frames-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: nebari-frames-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: nebari-frames-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: nebari-frames-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: nebari-frames-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: nebari-frames-feedstock step: merged --> Merged with a merge commit

### nebari-infrastructure-core

<!-- feedstock: nebari-infrastructure-core-feedstock role: refresh version: 0.19.0 build: 0 version_changed: true maintainers: rxm7706, killua156, pb01ka bot: none v1: no -->
- version `0.19.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/nebari-infrastructure-core-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/nebari-infrastructure-core-feedstock/tree/v1

- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: nebari-infrastructure-core-feedstock step: merged --> Merged with a merge commit

### niquests

<!-- feedstock: niquests-feedstock role: refresh version: 3.21.5 build: 0 version_changed: true maintainers: rxm7706, jan-janssen bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `3.21.5`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jan-janssen
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/niquests-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/niquests-feedstock/tree/v1

- [ ] <!-- feedstock: niquests-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: niquests-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: niquests-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: niquests-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: niquests-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: niquests-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: niquests-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: niquests-feedstock step: merged --> Merged with a merge commit

### ocrmypdf

<!-- feedstock: ocrmypdf-feedstock role: refresh version: 17.15.1 build: 0 version_changed: true maintainers: rxm7706, izahn, carlodri bot: none v1: no -->
- version `17.15.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @izahn, @carlodri
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/ocrmypdf-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/ocrmypdf-feedstock/tree/v1

- [ ] <!-- feedstock: ocrmypdf-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: ocrmypdf-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: ocrmypdf-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: ocrmypdf-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: ocrmypdf-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: ocrmypdf-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: ocrmypdf-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: ocrmypdf-feedstock step: merged --> Merged with a merge commit

### office2pdf

<!-- feedstock: office2pdf-feedstock role: refresh version: 0.11.1 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.11.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/office2pdf-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/office2pdf-feedstock/tree/v1

- [ ] <!-- feedstock: office2pdf-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: office2pdf-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: office2pdf-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: office2pdf-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: office2pdf-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: office2pdf-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: office2pdf-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: office2pdf-feedstock step: merged --> Merged with a merge commit

### office365-rest-python-client

<!-- feedstock: office365-rest-python-client-feedstock role: refresh version: 3.3.1 build: 0 version_changed: true maintainers: rxm7706, marcelotrevisani bot: automerge, update-grayskull v1: no -->
- version `3.3.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @marcelotrevisani
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/office365-rest-python-client-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/office365-rest-python-client-feedstock/tree/v1

- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: office365-rest-python-client-feedstock step: merged --> Merged with a merge commit

### openfeature-flagd-core

<!-- feedstock: openfeature-flagd-core-feedstock role: refresh version: 2.0.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka, jsmolic bot: none v1: no -->
- version `2.0.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openfeature-flagd-core-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openfeature-flagd-core-feedstock/tree/v1

- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openfeature-flagd-core-feedstock step: merged --> Merged with a merge commit

### openfeature-provider-flagd

<!-- feedstock: openfeature-provider-flagd-feedstock role: refresh version: 0.6.1 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `0.6.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openfeature-provider-flagd-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openfeature-provider-flagd-feedstock/tree/v1

- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openfeature-provider-flagd-feedstock step: merged --> Merged with a merge commit

### openfeature-sdk

<!-- feedstock: openfeature-sdk-feedstock role: refresh version: 0.11.0 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.11.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openfeature-sdk-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openfeature-sdk-feedstock/tree/v1

- [ ] <!-- feedstock: openfeature-sdk-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openfeature-sdk-feedstock step: merged --> Merged with a merge commit

### openlineage-airflow

<!-- feedstock: openlineage-airflow-feedstock role: refresh version: 1.41.0 build: 1 version_changed: false maintainers: rxm7706, millsks, pb01ka, conda-forge/openlineage-integration-common, conda-forge/openlineage-sql, conda-forge/openlineage-python bot: none v1: no -->
- version `1.41.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @millsks, @pb01ka, @conda-forge/openlineage-integration-common, @conda-forge/openlineage-sql, @conda-forge/openlineage-python
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openlineage-airflow-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openlineage-airflow-feedstock/tree/v1

- [ ] <!-- feedstock: openlineage-airflow-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openlineage-airflow-feedstock step: merged --> Merged with a merge commit

### openlineage-dbt

<!-- feedstock: openlineage-dbt-feedstock role: refresh version: 1.56.0 build: 0 version_changed: true maintainers: rxm7706, millsks, conda-forge/openlineage-integration-common, conda-forge/openlineage-sql, conda-forge/openlineage-python bot: hint-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.56.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @millsks, @conda-forge/openlineage-integration-common, @conda-forge/openlineage-sql, @conda-forge/openlineage-python
- bot: hint-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openlineage-dbt-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openlineage-dbt-feedstock/tree/v1

- [ ] <!-- feedstock: openlineage-dbt-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openlineage-dbt-feedstock step: merged --> Merged with a merge commit

### openlineage-integration-common

<!-- feedstock: openlineage-integration-common-feedstock role: refresh version: 1.56.0 build: 0 version_changed: true maintainers: rxm7706, millsks, conda-forge/openlineage-sql, conda-forge/openlineage-python bot: update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.56.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @millsks, @conda-forge/openlineage-sql, @conda-forge/openlineage-python
- bot: update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openlineage-integration-common-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openlineage-integration-common-feedstock/tree/v1

- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openlineage-integration-common-feedstock step: merged --> Merged with a merge commit

### openlineage-python

<!-- feedstock: openlineage-python-feedstock role: refresh version: 1.56.0 build: 0 version_changed: true maintainers: rxm7706, millsks, xylar bot: automerge, hint-all, check_solvable, run_deps_from_wheel v1: no -->
- version `1.56.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @millsks, @xylar
- bot: automerge, hint-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openlineage-python-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openlineage-python-feedstock/tree/v1

- [ ] <!-- feedstock: openlineage-python-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openlineage-python-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openlineage-python-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openlineage-python-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openlineage-python-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openlineage-python-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openlineage-python-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openlineage-python-feedstock step: merged --> Merged with a merge commit

### openlineage-sql

<!-- feedstock: openlineage-sql-feedstock role: refresh version: 1.56.0 build: 0 version_changed: true maintainers: rxm7706, millsks bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.56.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @millsks
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openlineage-sql-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openlineage-sql-feedstock/tree/v1

- [ ] <!-- feedstock: openlineage-sql-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openlineage-sql-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openlineage-sql-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openlineage-sql-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openlineage-sql-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openlineage-sql-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openlineage-sql-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openlineage-sql-feedstock step: merged --> Merged with a merge commit

### openllm

<!-- feedstock: openllm-feedstock role: refresh version: 0.6.30 build: 1 version_changed: false maintainers: rxm7706, conda-forge/openllm-client, conda-forge/openllm-core, pb01ka bot: none v1: no -->
- version `0.6.30`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/openllm-client, @conda-forge/openllm-core, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openllm-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openllm-feedstock/tree/v1

- [ ] <!-- feedstock: openllm-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openllm-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openllm-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openllm-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openllm-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openllm-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openllm-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openllm-feedstock step: merged --> Merged with a merge commit

### openllm-client

<!-- feedstock: openllm-client-feedstock role: refresh version: 0.5.7 build: 2 version_changed: false maintainers: rxm7706, conda-forge/openllm-core bot: none v1: no -->
- version `0.5.7`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @conda-forge/openllm-core
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openllm-client-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openllm-client-feedstock/tree/v1

- [ ] <!-- feedstock: openllm-client-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openllm-client-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openllm-client-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openllm-client-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openllm-client-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openllm-client-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openllm-client-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openllm-client-feedstock step: merged --> Merged with a merge commit

### openmetadata-airflow-managed-apis

<!-- feedstock: openmetadata-airflow-managed-apis-feedstock role: refresh version: 0.11.5.3 build: 2 version_changed: false maintainers: rxm7706, elanqo bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.11.5.3`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @elanqo
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/openmetadata-airflow-managed-apis-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/openmetadata-airflow-managed-apis-feedstock/tree/v1

- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: openmetadata-airflow-managed-apis-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-otlp

<!-- feedstock: opentelemetry-exporter-otlp-feedstock role: refresh version: 1.46.1 build: 0 version_changed: true maintainers: rxm7706, pb01ka, mariusvniekerk, conda-forge/opentelemetry-api, conda-forge/opentelemetry-proto, conda-forge/opentelemetry-sdk, conda-forge/opentelemetry-exporter-otlp-proto-common, conda-forge/opentelemetry-exporter-otlp-proto-grpc, conda-forge/opentelemetry-exporter-otlp-proto-http, xhochy bot: automerge, update-grayskull, check_solvable v1: no -->
- version `1.46.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka, @mariusvniekerk, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-proto, @conda-forge/opentelemetry-sdk, @conda-forge/opentelemetry-exporter-otlp-proto-common, @conda-forge/opentelemetry-exporter-otlp-proto-grpc, @conda-forge/opentelemetry-exporter-otlp-proto-http, @xhochy
- bot: automerge, update-grayskull, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-otlp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-otlp-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-otlp-proto-grpc

<!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock role: refresh version: 1.46.1 build: 0 version_changed: true maintainers: rxm7706, mariusvniekerk, xhochy, conda-forge/opentelemetry-api, conda-forge/opentelemetry-proto, conda-forge/opentelemetry-sdk, conda-forge/opentelemetry-exporter-otlp-proto-common bot: automerge, update-grayskull, check_solvable v1: no -->
- version `1.46.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mariusvniekerk, @xhochy, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-proto, @conda-forge/opentelemetry-sdk, @conda-forge/opentelemetry-exporter-otlp-proto-common
- bot: automerge, update-grayskull, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-otlp-proto-grpc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-otlp-proto-grpc-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-grpc-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-otlp-proto-http

<!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock role: refresh version: 1.46.1 build: 0 version_changed: true maintainers: rxm7706, mariusvniekerk, conda-forge/opentelemetry-api, conda-forge/opentelemetry-proto, conda-forge/opentelemetry-sdk, conda-forge/opentelemetry-exporter-otlp-proto-common, xhochy bot: automerge, update-grayskull, check_solvable v1: no -->
- version `1.46.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mariusvniekerk, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-proto, @conda-forge/opentelemetry-sdk, @conda-forge/opentelemetry-exporter-otlp-proto-common, @xhochy
- bot: automerge, update-grayskull, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-otlp-proto-http-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-otlp-proto-http-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-otlp-proto-http-feedstock step: merged --> Merged with a merge commit

### opentelemetry-exporter-prometheus

<!-- feedstock: opentelemetry-exporter-prometheus-feedstock role: refresh version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, thewchan, conda-forge/opentelemetry-api, conda-forge/opentelemetry-sdk, zbowling bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @thewchan, @conda-forge/opentelemetry-api, @conda-forge/opentelemetry-sdk, @zbowling
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-exporter-prometheus-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-exporter-prometheus-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-exporter-prometheus-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation

<!-- feedstock: opentelemetry-instrumentation-feedstock role: refresh version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, timkpaine, twoodwark, mariusvniekerk, conda-forge/opentelemetry-api, jsmolic bot: automerge, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @timkpaine, @twoodwark, @mariusvniekerk, @conda-forge/opentelemetry-api, @jsmolic
- bot: automerge, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-asyncio

<!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock role: refresh version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-asyncio-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-asyncio-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-asyncio-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-boto3sqs

<!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock role: refresh version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-boto3sqs-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-boto3sqs-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-boto3sqs-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-click

<!-- feedstock: opentelemetry-instrumentation-click-feedstock role: refresh version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, jsmolic, pb01ka, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic, @pb01ka, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-click-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-click-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-click-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-confluent-kafka

<!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock role: refresh version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, jsmolic bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-confluent-kafka-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-confluent-kafka-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-confluent-kafka-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-kafka-python

<!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock role: refresh version: 0.67b1 build: 1 version_changed: false maintainers: rxm7706, jsmolic bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-kafka-python-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-kafka-python-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-kafka-python-feedstock step: merged --> Merged with a merge commit

### opentelemetry-instrumentation-tortoiseorm

<!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock role: refresh version: 0.67b1 build: 0 version_changed: true maintainers: rxm7706, conda-forge/opentelemetry-api bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.67b1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/opentelemetry-api
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-instrumentation-tortoiseorm-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-instrumentation-tortoiseorm-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-instrumentation-tortoiseorm-feedstock step: merged --> Merged with a merge commit

### opentelemetry-resourcedetector-gcp

<!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock role: refresh version: 1.14.0 build: 1 version_changed: false maintainers: rxm7706, jsmolic bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.14.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/opentelemetry-resourcedetector-gcp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/opentelemetry-resourcedetector-gcp-feedstock/tree/v1

- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: opentelemetry-resourcedetector-gcp-feedstock step: merged --> Merged with a merge commit

### pdfplumber

<!-- feedstock: pdfplumber-feedstock role: refresh version: 0.11.11 build: 0 version_changed: true maintainers: rxm7706, kellend-git bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.11.11`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @kellend-git
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pdfplumber-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pdfplumber-feedstock/tree/v1

- [ ] <!-- feedstock: pdfplumber-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pdfplumber-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pdfplumber-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pdfplumber-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pdfplumber-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pdfplumber-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pdfplumber-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pdfplumber-feedstock step: merged --> Merged with a merge commit

### pgjdbc

<!-- feedstock: pgjdbc-feedstock role: refresh version: 42.7.15 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, hint-all, check_solvable v1: no -->
- version `42.7.15`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, hint-all, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pgjdbc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pgjdbc-feedstock/tree/v1

- [ ] <!-- feedstock: pgjdbc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pgjdbc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pgjdbc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pgjdbc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pgjdbc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pgjdbc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pgjdbc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pgjdbc-feedstock step: merged --> Merged with a merge commit

### pigar

<!-- feedstock: pigar-feedstock role: refresh version: 2.2.0 build: 1 version_changed: false maintainers: rxm7706, jakirkham bot: automerge, update-all v1: no -->
- version `2.2.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jakirkham
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pigar-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pigar-feedstock/tree/v1

- [ ] <!-- feedstock: pigar-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pigar-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pigar-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pigar-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pigar-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pigar-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pigar-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pigar-feedstock step: merged --> Merged with a merge commit

### pillow-heif

<!-- feedstock: pillow-heif-feedstock role: refresh version: 1.9.0 build: 0 version_changed: true maintainers: rxm7706, jeongseok-meta bot: automerge v1: no -->
- version `1.9.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jeongseok-meta
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pillow-heif-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pillow-heif-feedstock/tree/v1

- [ ] <!-- feedstock: pillow-heif-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pillow-heif-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pillow-heif-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pillow-heif-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pillow-heif-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pillow-heif-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pillow-heif-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pillow-heif-feedstock step: merged --> Merged with a merge commit

### pip-audit

<!-- feedstock: pip-audit-feedstock role: refresh version: 2.10.1 build: 1 version_changed: false maintainers: rxm7706, sugatoray bot: automerge, update-all v1: no -->
- version `2.10.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @sugatoray
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pip-audit-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pip-audit-feedstock/tree/v1

- [ ] <!-- feedstock: pip-audit-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pip-audit-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pip-audit-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pip-audit-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pip-audit-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pip-audit-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pip-audit-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pip-audit-feedstock step: merged --> Merged with a merge commit

### pipdeptree

<!-- feedstock: pipdeptree-feedstock role: refresh version: 4.2.19 build: 0 version_changed: true maintainers: rxm7706, dlqqq, cdiener bot: automerge, update-grayskull v1: no -->
- version `4.2.19`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @dlqqq, @cdiener
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pipdeptree-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pipdeptree-feedstock/tree/v1

- [ ] <!-- feedstock: pipdeptree-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pipdeptree-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pipdeptree-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pipdeptree-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pipdeptree-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pipdeptree-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pipdeptree-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pipdeptree-feedstock step: merged --> Merged with a merge commit

### pngquant

<!-- feedstock: pngquant-feedstock role: refresh version: 3.0.3 build: 0 version_changed: true maintainers: rxm7706, izahn, killua156, soapy1, owenlamont bot: automerge, check_solvable v1: no -->
- version `3.0.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @izahn, @killua156, @soapy1, @owenlamont
- bot: automerge, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pngquant-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pngquant-feedstock/tree/v1

- [ ] <!-- feedstock: pngquant-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pngquant-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pngquant-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pngquant-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pngquant-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pngquant-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pngquant-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pngquant-feedstock step: merged --> Merged with a merge commit

### poetry-conda

<!-- feedstock: poetry-conda-feedstock role: refresh version: 0.1.7 build: 1 version_changed: false maintainers: rxm7706, renan-r-santos bot: automerge, update-grayskull v1: no -->
- version `0.1.7`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @renan-r-santos
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/poetry-conda-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/poetry-conda-feedstock/tree/v1

- [ ] <!-- feedstock: poetry-conda-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: poetry-conda-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: poetry-conda-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: poetry-conda-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: poetry-conda-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: poetry-conda-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: poetry-conda-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: poetry-conda-feedstock step: merged --> Merged with a merge commit

### pptxgenjs-plus

<!-- feedstock: pptxgenjs-plus-feedstock role: refresh version: 4.4.2 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `4.4.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pptxgenjs-plus-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pptxgenjs-plus-feedstock/tree/v1

- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pptxgenjs-plus-feedstock step: merged --> Merged with a merge commit

### primp

<!-- feedstock: primp-feedstock role: refresh version: 2.0.2 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `2.0.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/primp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/primp-feedstock/tree/v1

- [ ] <!-- feedstock: primp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: primp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: primp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: primp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: primp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: primp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: primp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: primp-feedstock step: merged --> Merged with a merge commit

### prometheus-fastapi-instrumentator

<!-- feedstock: prometheus-fastapi-instrumentator-feedstock role: refresh version: 8.1.1 build: 0 version_changed: true maintainers: rxm7706, lsetiawan bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `8.1.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @lsetiawan
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/prometheus-fastapi-instrumentator-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/prometheus-fastapi-instrumentator-feedstock/tree/v1

- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: prometheus-fastapi-instrumentator-feedstock step: merged --> Merged with a merge commit

### py-yaml12

<!-- feedstock: py-yaml12-feedstock role: refresh version: 0.2.1 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `0.2.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/py-yaml12-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/py-yaml12-feedstock/tree/v1

- [ ] <!-- feedstock: py-yaml12-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: py-yaml12-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: py-yaml12-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: py-yaml12-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: py-yaml12-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: py-yaml12-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: py-yaml12-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: py-yaml12-feedstock step: merged --> Merged with a merge commit

### pygwalker

<!-- feedstock: pygwalker-feedstock role: refresh version: 0.5.0.4 build: 1 version_changed: false maintainers: rxm7706, gabrielcnr, Asm-Def, longxiaofei bot: automerge v1: no -->
- version `0.5.0.4`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @gabrielcnr, @Asm-Def, @longxiaofei
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pygwalker-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pygwalker-feedstock/tree/v1

- [ ] <!-- feedstock: pygwalker-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pygwalker-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pygwalker-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pygwalker-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pygwalker-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pygwalker-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pygwalker-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pygwalker-feedstock step: merged --> Merged with a merge commit

### pyicu

<!-- feedstock: pyicu-feedstock role: refresh version: 2.17 build: 0 version_changed: true maintainers: rxm7706, cu8blank bot: automerge v1: no -->
- version `2.17`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cu8blank
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pyicu-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pyicu-feedstock/tree/v1

- [ ] <!-- feedstock: pyicu-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pyicu-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pyicu-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pyicu-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pyicu-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pyicu-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pyicu-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pyicu-feedstock step: merged --> Merged with a merge commit

### pylint-plugin-utils

<!-- feedstock: pylint-plugin-utils-feedstock role: refresh version: 0.9.0 build: 1 version_changed: false maintainers: rxm7706, jakirkham bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.9.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jakirkham
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pylint-plugin-utils-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pylint-plugin-utils-feedstock/tree/v1

- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pylint-plugin-utils-feedstock step: merged --> Merged with a merge commit

### pysqlite3

<!-- feedstock: pysqlite3-feedstock role: refresh version: 0.6.2 build: 1 version_changed: false maintainers: rxm7706, psortos, mxr-conda bot: automerge, update-grayskull v1: no -->
- version `0.6.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @psortos, @mxr-conda
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pysqlite3-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pysqlite3-feedstock/tree/v1

- [ ] <!-- feedstock: pysqlite3-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pysqlite3-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pysqlite3-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pysqlite3-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pysqlite3-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pysqlite3-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pysqlite3-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pysqlite3-feedstock step: merged --> Merged with a merge commit

### pytest-instafail

<!-- feedstock: pytest-instafail-feedstock role: refresh version: 0.5.0 build: 2 version_changed: false maintainers: rxm7706, asford bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.5.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @asford
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pytest-instafail-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pytest-instafail-feedstock/tree/v1

- [ ] <!-- feedstock: pytest-instafail-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pytest-instafail-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pytest-instafail-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pytest-instafail-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pytest-instafail-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pytest-instafail-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pytest-instafail-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pytest-instafail-feedstock step: merged --> Merged with a merge commit

### pytest-robotframework

<!-- feedstock: pytest-robotframework-feedstock role: refresh version: 4.7.0 build: 0 version_changed: true maintainers: rxm7706, DetachHead bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `4.7.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @DetachHead
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/pytest-robotframework-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/pytest-robotframework-feedstock/tree/v1

- [ ] <!-- feedstock: pytest-robotframework-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: pytest-robotframework-feedstock step: merged --> Merged with a merge commit

### python-flanker

<!-- feedstock: python-flanker-feedstock role: refresh version: 0.9.11 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `0.9.11`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/python-flanker-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/python-flanker-feedstock/tree/v1

- [ ] <!-- feedstock: python-flanker-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: python-flanker-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: python-flanker-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: python-flanker-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: python-flanker-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: python-flanker-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: python-flanker-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: python-flanker-feedstock step: merged --> Merged with a merge commit

### python-openid2

<!-- feedstock: python-openid2-feedstock role: refresh version: 3.2 build: 7 version_changed: false maintainers: rxm7706, mxr-conda, jsmolic bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `3.2`
- build number `7`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda, @jsmolic
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/python-openid2-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/python-openid2-feedstock/tree/v1

- [ ] <!-- feedstock: python-openid2-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: python-openid2-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: python-openid2-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: python-openid2-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: python-openid2-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: python-openid2-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: python-openid2-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: python-openid2-feedstock step: merged --> Merged with a merge commit

### radon

<!-- feedstock: radon-feedstock role: refresh version: 6.0.1 build: 2 version_changed: false maintainers: rxm7706, igortg, tonybaloney bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `6.0.1`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @igortg, @tonybaloney
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/radon-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/radon-feedstock/tree/v1

- [ ] <!-- feedstock: radon-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: radon-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: radon-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: radon-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: radon-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: radon-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: radon-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: radon-feedstock step: merged --> Merged with a merge commit

### rcssmin

<!-- feedstock: rcssmin-feedstock role: refresh version: 1.3.0 build: 2 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `1.3.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/rcssmin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/rcssmin-feedstock/tree/v1

- [ ] <!-- feedstock: rcssmin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: rcssmin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: rcssmin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: rcssmin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: rcssmin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: rcssmin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: rcssmin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: rcssmin-feedstock step: merged --> Merged with a merge commit

### redis-py

<!-- feedstock: redis-py-feedstock role: refresh version: 8.2.0 build: 0 version_changed: true maintainers: rxm7706, kwilcox, daf bot: automerge, update-grayskull v1: no -->
- version `8.2.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @kwilcox, @daf
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/redis-py-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/redis-py-feedstock/tree/v1

- [ ] <!-- feedstock: redis-py-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: redis-py-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: redis-py-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: redis-py-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: redis-py-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: redis-py-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: redis-py-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: redis-py-feedstock step: merged --> Merged with a merge commit

### redshift_connector

<!-- feedstock: redshift_connector-feedstock role: refresh version: 2.2.0 build: 0 version_changed: true maintainers: rxm7706, Brooke-white, bsharifi, personal-naveenkumar, vahid110 bot: none v1: no -->
- version `2.2.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @Brooke-white, @bsharifi, @personal-naveenkumar, @vahid110
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/redshift_connector-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/redshift_connector-feedstock/tree/v1

- [ ] <!-- feedstock: redshift_connector-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: redshift_connector-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: redshift_connector-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: redshift_connector-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: redshift_connector-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: redshift_connector-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: redshift_connector-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: redshift_connector-feedstock step: merged --> Merged with a merge commit

### repoze.lru

<!-- feedstock: repoze.lru-feedstock role: refresh version: 0.8 build: 1 version_changed: false maintainers: rxm7706, nicoddemus bot: none v1: no -->
- version `0.8`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @nicoddemus
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/repoze.lru-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/repoze.lru-feedstock/tree/v1

- [ ] <!-- feedstock: repoze.lru-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: repoze.lru-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: repoze.lru-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: repoze.lru-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: repoze.lru-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: repoze.lru-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: repoze.lru-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: repoze.lru-feedstock step: merged --> Merged with a merge commit

### rise

<!-- feedstock: rise-feedstock role: refresh version: 5.7.1 build: 6 version_changed: false maintainers: rxm7706, cshaley, sannykr, damianavila, parmentelat bot: none v1: no -->
- version `5.7.1`
- build number `6`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr, @damianavila, @parmentelat
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/rise-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/rise-feedstock/tree/v1

- [ ] <!-- feedstock: rise-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: rise-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: rise-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: rise-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: rise-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: rise-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: rise-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: rise-feedstock step: merged --> Merged with a merge commit

### rjsmin

<!-- feedstock: rjsmin-feedstock role: refresh version: 1.3.0 build: 2 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-grayskull v1: no -->
- version `1.3.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/rjsmin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/rjsmin-feedstock/tree/v1

- [ ] <!-- feedstock: rjsmin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: rjsmin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: rjsmin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: rjsmin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: rjsmin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: rjsmin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: rjsmin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: rjsmin-feedstock step: merged --> Merged with a merge commit

### robocorp

<!-- feedstock: robocorp-feedstock role: refresh version: 3.2.0 build: 0 version_changed: true maintainers: rxm7706, zaigner, conda-forge/robocorp-tasks, conda-forge/robocorp-log, conda-forge/robocorp-workitems, conda-forge/robocorp-vault, conda-forge/robocorp-storage bot: automerge, update-grayskull v1: no -->
- version `3.2.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @zaigner, @conda-forge/robocorp-tasks, @conda-forge/robocorp-log, @conda-forge/robocorp-workitems, @conda-forge/robocorp-vault, @conda-forge/robocorp-storage
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/robocorp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/robocorp-feedstock/tree/v1

- [ ] <!-- feedstock: robocorp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: robocorp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: robocorp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: robocorp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: robocorp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: robocorp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: robocorp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: robocorp-feedstock step: merged --> Merged with a merge commit

### robocorp-tasks

<!-- feedstock: robocorp-tasks-feedstock role: refresh version: 4.1.1 build: 1 version_changed: false maintainers: rxm7706, zaigner bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `4.1.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @zaigner
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/robocorp-tasks-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/robocorp-tasks-feedstock/tree/v1

- [ ] <!-- feedstock: robocorp-tasks-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: robocorp-tasks-feedstock step: merged --> Merged with a merge commit

### robocorp-workitems

<!-- feedstock: robocorp-workitems-feedstock role: refresh version: 1.6.0 build: 1 version_changed: false maintainers: rxm7706, zaigner bot: automerge, update-all v1: no -->
- version `1.6.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @zaigner
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/robocorp-workitems-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/robocorp-workitems-feedstock/tree/v1

- [ ] <!-- feedstock: robocorp-workitems-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: robocorp-workitems-feedstock step: merged --> Merged with a merge commit

### ruamel.yaml.jinja2

<!-- feedstock: ruamel.yaml.jinja2-feedstock role: refresh version: 0.2.7 build: 2 version_changed: false maintainers: rxm7706, marcelotrevisani bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.2.7`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @marcelotrevisani
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/ruamel.yaml.jinja2-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/ruamel.yaml.jinja2-feedstock/tree/v1

- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: ruamel.yaml.jinja2-feedstock step: merged --> Merged with a merge commit

### selectolax

<!-- feedstock: selectolax-feedstock role: refresh version: 1.0.2 build: 1 version_changed: false maintainers: rxm7706, soapy1 bot: automerge, update-grayskull v1: no -->
- version `1.0.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @soapy1
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/selectolax-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/selectolax-feedstock/tree/v1

- [ ] <!-- feedstock: selectolax-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: selectolax-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: selectolax-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: selectolax-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: selectolax-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: selectolax-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: selectolax-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: selectolax-feedstock step: merged --> Merged with a merge commit

### skranger

<!-- feedstock: skranger-feedstock role: refresh version: 0.8.0 build: 7 version_changed: false maintainers: rxm7706, jsmolic bot: automerge v1: no -->
- version `0.8.0`
- build number `7`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/skranger-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/skranger-feedstock/tree/v1

- [ ] <!-- feedstock: skranger-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: skranger-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: skranger-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: skranger-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: skranger-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: skranger-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: skranger-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: skranger-feedstock step: merged --> Merged with a merge commit

### solvor

<!-- feedstock: solvor-feedstock role: refresh version: 1.1.0 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `1.1.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/solvor-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/solvor-feedstock/tree/v1

- [ ] <!-- feedstock: solvor-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: solvor-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: solvor-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: solvor-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: solvor-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: solvor-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: solvor-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: solvor-feedstock step: merged --> Merged with a merge commit

### sphinx-external-toc

<!-- feedstock: sphinx-external-toc-feedstock role: refresh version: 1.1.0 build: 1 version_changed: false maintainers: rxm7706, choldgraf bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.1.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @choldgraf
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/sphinx-external-toc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/sphinx-external-toc-feedstock/tree/v1

- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: sphinx-external-toc-feedstock step: merged --> Merged with a merge commit

### splunk-opentelemetry

<!-- feedstock: splunk-opentelemetry-feedstock role: refresh version: 2.14.0 build: 0 version_changed: true maintainers: rxm7706, jsmolic, soapy1 bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `2.14.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic, @soapy1
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/splunk-opentelemetry-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/splunk-opentelemetry-feedstock/tree/v1

- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: splunk-opentelemetry-feedstock step: merged --> Merged with a merge commit

### sqlalchemy-dremio

<!-- feedstock: sqlalchemy-dremio-feedstock role: refresh version: 3.0.5 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `3.0.5`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/sqlalchemy-dremio-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/sqlalchemy-dremio-feedstock/tree/v1

- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: sqlalchemy-dremio-feedstock step: merged --> Merged with a merge commit

### sqlmesh

<!-- feedstock: sqlmesh-feedstock role: refresh version: 0.236.4 build: 0 version_changed: true maintainers: rxm7706, fhoehle bot: automerge, update-grayskull v1: no -->
- version `0.236.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @fhoehle
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/sqlmesh-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/sqlmesh-feedstock/tree/v1

- [ ] <!-- feedstock: sqlmesh-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: sqlmesh-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: sqlmesh-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: sqlmesh-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: sqlmesh-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: sqlmesh-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: sqlmesh-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: sqlmesh-feedstock step: merged --> Merged with a merge commit

### stringzilla

<!-- feedstock: stringzilla-feedstock role: refresh version: 5.3.2 build: 0 version_changed: true maintainers: rxm7706, mukhery, pb01ka bot: automerge, update-grayskull v1: no -->
- version `5.3.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @mukhery, @pb01ka
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/stringzilla-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/stringzilla-feedstock/tree/v1

- [ ] <!-- feedstock: stringzilla-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: stringzilla-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: stringzilla-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: stringzilla-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: stringzilla-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: stringzilla-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: stringzilla-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: stringzilla-feedstock step: merged --> Merged with a merge commit

### textstat

<!-- feedstock: textstat-feedstock role: refresh version: 0.7.13 build: 1 version_changed: false maintainers: rxm7706, mxr-conda, mwilson8, oblute, benhuff bot: automerge, update-grayskull v1: no -->
- version `0.7.13`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @mxr-conda, @mwilson8, @oblute, @benhuff
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/textstat-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/textstat-feedstock/tree/v1

- [ ] <!-- feedstock: textstat-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: textstat-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: textstat-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: textstat-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: textstat-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: textstat-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: textstat-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: textstat-feedstock step: merged --> Merged with a merge commit

### tika-client

<!-- feedstock: tika-client-feedstock role: refresh version: 2.0.0 build: 0 version_changed: true maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `2.0.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tika-client-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tika-client-feedstock/tree/v1

- [ ] <!-- feedstock: tika-client-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tika-client-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tika-client-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tika-client-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tika-client-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tika-client-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tika-client-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tika-client-feedstock step: merged --> Merged with a merge commit

### timelib

<!-- feedstock: timelib-feedstock role: refresh version: 0.3.0 build: 4 version_changed: false maintainers: rxm7706, jsmolic bot: none v1: no -->
- version `0.3.0`
- build number `4`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/timelib-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/timelib-feedstock/tree/v1

- [ ] <!-- feedstock: timelib-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: timelib-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: timelib-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: timelib-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: timelib-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: timelib-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: timelib-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: timelib-feedstock step: merged --> Merged with a merge commit

### tox

<!-- feedstock: tox-feedstock role: refresh version: 4.68.3 build: 0 version_changed: true maintainers: rxm7706, cshaley, kalefranz, sannykr, bollwyvl bot: hint-all v1: no -->
- version `4.68.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @cshaley, @kalefranz, @sannykr, @bollwyvl
- bot: hint-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tox-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tox-feedstock/tree/v1

- [ ] <!-- feedstock: tox-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tox-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tox-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tox-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tox-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tox-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tox-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tox-feedstock step: merged --> Merged with a merge commit

### tree-sitter-c

<!-- feedstock: tree-sitter-c-feedstock role: refresh version: 0.24.2 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.24.2`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-c-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-c-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-c-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-c-feedstock step: merged --> Merged with a merge commit

### tree-sitter-cpp

<!-- feedstock: tree-sitter-cpp-feedstock role: refresh version: 0.23.4 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.23.4`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-cpp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-cpp-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-cpp-feedstock step: merged --> Merged with a merge commit

### tree-sitter-elixir

<!-- feedstock: tree-sitter-elixir-feedstock role: refresh version: 0.3.5 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.3.5`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-elixir-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-elixir-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-elixir-feedstock step: merged --> Merged with a merge commit

### tree-sitter-fortran

<!-- feedstock: tree-sitter-fortran-feedstock role: refresh version: 0.6.0 build: 3 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.6.0`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-fortran-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-fortran-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-fortran-feedstock step: merged --> Merged with a merge commit

### tree-sitter-go

<!-- feedstock: tree-sitter-go-feedstock role: refresh version: 0.25.0 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.25.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-go-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-go-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-go-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-go-feedstock step: merged --> Merged with a merge commit

### tree-sitter-groovy

<!-- feedstock: tree-sitter-groovy-feedstock role: refresh version: 0.1.2 build: 3 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.1.2`
- build number `3`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-groovy-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-groovy-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-groovy-feedstock step: merged --> Merged with a merge commit

### tree-sitter-java

<!-- feedstock: tree-sitter-java-feedstock role: refresh version: 0.23.5 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.23.5`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-java-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-java-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-java-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-java-feedstock step: merged --> Merged with a merge commit

### tree-sitter-javascript

<!-- feedstock: tree-sitter-javascript-feedstock role: refresh version: 0.25.0 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.25.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-javascript-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-javascript-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-javascript-feedstock step: merged --> Merged with a merge commit

### tree-sitter-json

<!-- feedstock: tree-sitter-json-feedstock role: refresh version: 0.24.8 build: 2 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.24.8`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-json-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-json-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-json-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-json-feedstock step: merged --> Merged with a merge commit

### tree-sitter-julia

<!-- feedstock: tree-sitter-julia-feedstock role: refresh version: 0.25.0 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.25.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-julia-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-julia-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-julia-feedstock step: merged --> Merged with a merge commit

### tree-sitter-kotlin

<!-- feedstock: tree-sitter-kotlin-feedstock role: refresh version: 1.1.0 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.1.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-kotlin-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-kotlin-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-kotlin-feedstock step: merged --> Merged with a merge commit

### tree-sitter-lua

<!-- feedstock: tree-sitter-lua-feedstock role: refresh version: 0.5.0 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.5.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-lua-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-lua-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-lua-feedstock step: merged --> Merged with a merge commit

### tree-sitter-markdown

<!-- feedstock: tree-sitter-markdown-feedstock role: refresh version: 0.5.4 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.5.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-markdown-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-markdown-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-markdown-feedstock step: merged --> Merged with a merge commit

### tree-sitter-objc

<!-- feedstock: tree-sitter-objc-feedstock role: refresh version: 3.0.2 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `3.0.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-objc-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-objc-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-objc-feedstock step: merged --> Merged with a merge commit

### tree-sitter-php

<!-- feedstock: tree-sitter-php-feedstock role: refresh version: 0.25.2 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.25.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-php-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-php-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-php-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-php-feedstock step: merged --> Merged with a merge commit

### tree-sitter-powershell

<!-- feedstock: tree-sitter-powershell-feedstock role: refresh version: 0.26.6 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.26.6`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-powershell-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-powershell-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-powershell-feedstock step: merged --> Merged with a merge commit

### tree-sitter-ruby

<!-- feedstock: tree-sitter-ruby-feedstock role: refresh version: 0.23.1 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.23.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-ruby-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-ruby-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-ruby-feedstock step: merged --> Merged with a merge commit

### tree-sitter-rust

<!-- feedstock: tree-sitter-rust-feedstock role: refresh version: 0.24.2 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.24.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-rust-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-rust-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-rust-feedstock step: merged --> Merged with a merge commit

### tree-sitter-scala

<!-- feedstock: tree-sitter-scala-feedstock role: refresh version: 0.26.14 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.26.14`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-scala-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-scala-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-scala-feedstock step: merged --> Merged with a merge commit

### tree-sitter-swift

<!-- feedstock: tree-sitter-swift-feedstock role: refresh version: 0.7.4 build: 0 version_changed: true maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.7.4`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-swift-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-swift-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-swift-feedstock step: merged --> Merged with a merge commit

### tree-sitter-typescript

<!-- feedstock: tree-sitter-typescript-feedstock role: refresh version: 0.23.2 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.23.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-typescript-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-typescript-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-typescript-feedstock step: merged --> Merged with a merge commit

### tree-sitter-verilog

<!-- feedstock: tree-sitter-verilog-feedstock role: refresh version: 1.0.3 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.0.3`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-verilog-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-verilog-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-verilog-feedstock step: merged --> Merged with a merge commit

### tree-sitter-zig

<!-- feedstock: tree-sitter-zig-feedstock role: refresh version: 1.1.2 build: 1 version_changed: false maintainers: rxm7706, killua156, mgorny bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `1.1.2`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @killua156, @mgorny
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/tree-sitter-zig-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/tree-sitter-zig-feedstock/tree/v1

- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: tree-sitter-zig-feedstock step: merged --> Merged with a merge commit

### trufflehogregexes

<!-- feedstock: trufflehogregexes-feedstock role: refresh version: 0.0.7 build: 2 version_changed: false maintainers: rxm7706, cshaley bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `0.0.7`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/trufflehogregexes-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/trufflehogregexes-feedstock/tree/v1

- [ ] <!-- feedstock: trufflehogregexes-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: trufflehogregexes-feedstock step: merged --> Merged with a merge commit

### types-lxml

<!-- feedstock: types-lxml-feedstock role: refresh version: 2026.2.16 build: 1 version_changed: false maintainers: rxm7706, zwelz3 bot: none v1: no -->
- version `2026.2.16`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @zwelz3
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/types-lxml-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/types-lxml-feedstock/tree/v1

- [ ] <!-- feedstock: types-lxml-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: types-lxml-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: types-lxml-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: types-lxml-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: types-lxml-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: types-lxml-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: types-lxml-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: types-lxml-feedstock step: merged --> Merged with a merge commit

### urllib3-future

<!-- feedstock: urllib3-future-feedstock role: refresh version: 2.25.910 build: 0 version_changed: true maintainers: rxm7706, jan-janssen bot: automerge, update-grayskull v1: no -->
- version `2.25.910`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @jan-janssen
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/urllib3-future-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/urllib3-future-feedstock/tree/v1

- [ ] <!-- feedstock: urllib3-future-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: urllib3-future-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: urllib3-future-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: urllib3-future-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: urllib3-future-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: urllib3-future-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: urllib3-future-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: urllib3-future-feedstock step: merged --> Merged with a merge commit

### visions

<!-- feedstock: visions-feedstock role: refresh version: 0.8.2 build: 0 version_changed: true maintainers: rxm7706, philip-khor bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `0.8.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @philip-khor
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/visions-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/visions-feedstock/tree/v1

- [ ] <!-- feedstock: visions-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: visions-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: visions-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: visions-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: visions-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: visions-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: visions-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: visions-feedstock step: merged --> Merged with a merge commit

### vlmrun

<!-- feedstock: vlmrun-feedstock role: refresh version: 0.9.3 build: 0 version_changed: true maintainers: rxm7706, pb01ka bot: none v1: no -->
- version `0.9.3`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pb01ka
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/vlmrun-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/vlmrun-feedstock/tree/v1

- [ ] <!-- feedstock: vlmrun-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: vlmrun-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: vlmrun-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: vlmrun-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: vlmrun-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: vlmrun-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: vlmrun-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: vlmrun-feedstock step: merged --> Merged with a merge commit

### vulture

<!-- feedstock: vulture-feedstock role: refresh version: 2.16 build: 1 version_changed: false maintainers: rxm7706, Zeitsperre, jakirkham bot: automerge, update-grayskull v1: no -->
- version `2.16`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @Zeitsperre, @jakirkham
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/vulture-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/vulture-feedstock/tree/v1

- [ ] <!-- feedstock: vulture-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: vulture-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: vulture-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: vulture-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: vulture-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: vulture-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: vulture-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: vulture-feedstock step: merged --> Merged with a merge commit

### wagtail

<!-- feedstock: wagtail-feedstock role: refresh version: 8.1.1 build: 0 version_changed: true maintainers: rxm7706, darynwhite bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `8.1.1`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @darynwhite
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/wagtail-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/wagtail-feedstock/tree/v1

- [ ] <!-- feedstock: wagtail-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: wagtail-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: wagtail-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: wagtail-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: wagtail-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: wagtail-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: wagtail-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: wagtail-feedstock step: merged --> Merged with a merge commit

### wagtail-bakery

<!-- feedstock: wagtail-bakery-feedstock role: refresh version: 0.8.0 build: 2 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge, update-all v1: no -->
- version `0.8.0`
- build number `2`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/wagtail-bakery-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/wagtail-bakery-feedstock/tree/v1

- [ ] <!-- feedstock: wagtail-bakery-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: wagtail-bakery-feedstock step: merged --> Merged with a merge commit

### wagtail-factories

<!-- feedstock: wagtail-factories-feedstock role: refresh version: 4.5.0 build: 1 version_changed: false maintainers: rxm7706, jsmolic bot: automerge, update-all v1: no -->
- version `4.5.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/wagtail-factories-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/wagtail-factories-feedstock/tree/v1

- [ ] <!-- feedstock: wagtail-factories-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: wagtail-factories-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: wagtail-factories-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: wagtail-factories-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: wagtail-factories-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: wagtail-factories-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: wagtail-factories-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: wagtail-factories-feedstock step: merged --> Merged with a merge commit

### wagtail-tinytableblock

<!-- feedstock: wagtail-tinytableblock-feedstock role: refresh version: 0.5.0 build: 1 version_changed: false maintainers: rxm7706, cshaley bot: none v1: no -->
- version `0.5.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley
- bot: none
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/wagtail-tinytableblock-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/wagtail-tinytableblock-feedstock/tree/v1

- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: wagtail-tinytableblock-feedstock step: merged --> Merged with a merge commit

### wagtailmedia

<!-- feedstock: wagtailmedia-feedstock role: refresh version: 0.19.1 build: 1 version_changed: false maintainers: rxm7706, jsmolic bot: automerge, update-all v1: no -->
- version `0.19.1`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @jsmolic
- bot: automerge, update-all
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/wagtailmedia-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/wagtailmedia-feedstock/tree/v1

- [ ] <!-- feedstock: wagtailmedia-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: wagtailmedia-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: wagtailmedia-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: wagtailmedia-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: wagtailmedia-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: wagtailmedia-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: wagtailmedia-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: wagtailmedia-feedstock step: merged --> Merged with a merge commit

### weasel

<!-- feedstock: weasel-feedstock role: refresh version: 1.1.0 build: 0 version_changed: true maintainers: rxm7706, conda-forge/spacy bot: automerge, update-grayskull v1: no -->
- version `1.1.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @conda-forge/spacy
- bot: automerge, update-grayskull
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/weasel-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/weasel-feedstock/tree/v1

- [ ] <!-- feedstock: weasel-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: weasel-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: weasel-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: weasel-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: weasel-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: weasel-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: weasel-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: weasel-feedstock step: merged --> Merged with a merge commit

### weasyprint

<!-- feedstock: weasyprint-feedstock role: refresh version: 70.0 build: 0 version_changed: true maintainers: rxm7706, liZe, mrandrewandrade bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `70.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @liZe, @mrandrewandrade
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/weasyprint-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/weasyprint-feedstock/tree/v1

- [ ] <!-- feedstock: weasyprint-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: weasyprint-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: weasyprint-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: weasyprint-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: weasyprint-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: weasyprint-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: weasyprint-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: weasyprint-feedstock step: merged --> Merged with a merge commit

### webassets

<!-- feedstock: webassets-feedstock role: refresh version: 3.0.0 build: 0 version_changed: true maintainers: rxm7706, pmlandwehr bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel v1: no -->
- version `3.0.0`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @pmlandwehr
- bot: automerge, update-grayskull, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/webassets-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/webassets-feedstock/tree/v1

- [ ] <!-- feedstock: webassets-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: webassets-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: webassets-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: webassets-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: webassets-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: webassets-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: webassets-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: webassets-feedstock step: merged --> Merged with a merge commit

### whitenoise

<!-- feedstock: whitenoise-feedstock role: refresh version: 6.12.0 build: 1 version_changed: false maintainers: rxm7706, cshaley, sannykr bot: automerge v1: no -->
- version `6.12.0`
- build number `1`
- version changed: no, build number was bumped
- maintainers: @rxm7706, @cshaley, @sannykr
- bot: automerge
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/whitenoise-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5Bx%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5B%20%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/whitenoise-feedstock/tree/v1

- [ ] <!-- feedstock: whitenoise-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: whitenoise-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: whitenoise-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: whitenoise-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: whitenoise-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: whitenoise-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: whitenoise-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: whitenoise-feedstock step: merged --> Merged with a merge commit

### zxing-cpp

<!-- feedstock: zxing-cpp-feedstock role: refresh version: 3.2.2 build: 0 version_changed: true maintainers: rxm7706, carlodri, TomNysWF bot: automerge, update-all, check_solvable, run_deps_from_wheel v1: no -->
- version `3.2.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @carlodri, @TomNysWF
- bot: automerge, update-all, check_solvable, run_deps_from_wheel
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/zxing-cpp-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/zxing-cpp-feedstock/tree/v1

- [ ] <!-- feedstock: zxing-cpp-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: zxing-cpp-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: zxing-cpp-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: zxing-cpp-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: zxing-cpp-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: zxing-cpp-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: zxing-cpp-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: zxing-cpp-feedstock step: merged --> Merged with a merge commit

### zxing-cpp-python

<!-- feedstock: zxing-cpp-python-feedstock role: refresh version: 3.2.2 build: 0 version_changed: true maintainers: rxm7706, carlodri bot: hint-all, check_solvable v1: no -->
- version `3.2.2`
- build number `0`
- version changed: yes, build number is 0
- maintainers: @rxm7706, @carlodri
- bot: hint-all, check_solvable
- v1 branch: no
- [Open the draft pull request](https://github.com/conda-forge/zxing-cpp-python-feedstock/compare/main...rxm7706:v1?quick_pull=1&title=Convert%20recipe%20from%20meta.yaml%20to%20v1%20recipe.yaml&body=Checklist%0A%2A%20%5Bx%5D%20Used%20a%20%5Bpersonal%20fork%20of%20the%20feedstock%20to%20propose%20changes%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23forking-and-pull-requests%29%0A%2A%20%5B%20%5D%20Bumped%20the%20build%20number%20%28if%20the%20version%20is%20unchanged%29%0A%2A%20%5Bx%5D%20Reset%20the%20build%20number%20to%20%600%60%20%28if%20the%20version%20changed%29%0A%2A%20%5B%20%5D%20%5BRe-rendered%5D%28https%3A%2F%2Fconda-forge.org%2Fdocs%2Fmaintainer%2Fupdating_pkgs.html%23rerendering-feedstocks%29%20with%20the%20latest%20%60conda-smithy%60%20%28Use%20the%20phrase%20%60%40conda-forge-admin%2C%20please%20rerender%60%20in%20a%20comment%20in%20this%20PR%20for%20automated%20rerendering%29%0A%2A%20%5Bx%5D%20Ensured%20the%20license%20file%20is%20being%20packaged.)
- branch: https://github.com/rxm7706/zxing-cpp-python-feedstock/tree/v1

- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: draft-pr-opened --> Draft pull request opened
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: rerender-requested --> Comment posted: `@conda-forge-admin, please rerender`
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: rerender-landed --> Rerender commit landed (subject starts with `MNT:`) and no checks are still pending
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: linter-excellent --> Newest conda-forge-admin linter comment is excellent, with no hints
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: checks-green --> Checks are green after the rerender
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: ready-for-review --> Pull request moved out of draft
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: co-maintainer-review --> Co-maintainers have had time to review
- [ ] <!-- feedstock: zxing-cpp-python-feedstock step: merged --> Merged with a merge commit
