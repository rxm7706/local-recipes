#!/usr/bin/env bash
# to-main.sh : move the four clones to the frozen main commit, for the full runs
set -euo pipefail; . "$(dirname "${BASH_SOURCE[0]}")/lib.sh"; quiet_or_stop; m="$(main_sha)"
prs | while read -r c _; do d="$WORK/clone-$c"; git -C "$d" checkout -q -f --detach "$m"; git -C "$d" update-ref refs/remotes/origin/main "$m"; install_envs "$d"; echo "clone-$c at main $(git -C "$d" rev-parse --short HEAD)"; done
