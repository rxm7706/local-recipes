#!/usr/bin/env bash
# setup.sh : four scratch clones, each at one frozen pull request, with every environment installed
set -euo pipefail; . "$(dirname "${BASH_SOURCE[0]}")/lib.sh"; quiet_or_stop
repo="$(sed -n 's/^repo = "\(.*\)"/\1/p' "$KIT/inputs.toml")"; mkdir -p "$WORK"
prs | while read -r c number head base; do
  d="$WORK/clone-$c"
  if [ ! -d "$d" ]; then
    # Only the first clone downloads the history; the others borrow its objects, so delete all four together.
    ref=(); for other in "$WORK"/clone-?; do [ -d "$other/.git" ] && { ref=(--reference "$other"); break; }; done
    # Git removes a clone that fails but not one that is killed, so an unfinished one never gets the final name.
    rm -rf "$d.partial"; git clone -q --no-checkout "${ref[@]}" "$repo" "$d.partial" < /dev/null; mv "$d.partial" "$d"
  fi
  git -C "$d" checkout -q -f --detach "$head"; git -C "$d" update-ref refs/remotes/origin/main "$base"
  install_envs "$d"; echo "clone-$c: PR $number at $(git -C "$d" rev-parse --short HEAD), base $(git -C "$d" rev-parse --short origin/main)"
done
