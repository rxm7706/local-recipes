#!/usr/bin/env bash
# run.sh TAG touched|full JOBS|default CLONE... : one preflight per clone, all at once, each in its own unit with an equal
# share of the free memory. Exits 3 when the machine is busy, 4 when it cannot
# measure at all and 5 when a run died; the experiment then has no result.
set -euo pipefail; [ $# -ge 4 ] || { echo 'usage: run.sh TAG touched|full JOBS|default CLONE...' >&2; exit 2; }
. "$(dirname "${BASH_SOURCE[0]}")/lib.sh"
tag=$1 scope=$2 jobs=$3; shift 3; quiet_or_stop; mkdir -p "$RUNS"
mem=$(($(free_memory) / $#)); jarg=""; [ "$jobs" = default ] || jarg="--jobs $jobs"; units=(); sampler=""; dead=""
for w in "$@"; do
  c="$WORK/clone-$w"; mkdir -p "$SCRATCH/perf-$w"; units+=("parallel-perf-$tag-$w")
  # A full run needs a change that selects every lane. Uncommitted, so no receipt is posted to GitHub. A touched run
  # must not see it.
  git -C "$c" checkout -q -- pixi.toml
  if [ "$scope" = full ]; then printf '\n# perf measurement: uncommitted, selects every lane\n' >> "$c/pixi.toml"; fi
  git -C "$c" rev-parse HEAD origin/main > "$RUNS/$tag-$w.sha"; rm -f "$RUNS/$tag-$w".{start,end,rc,mempeak,journal.json}
done
# However this script ends, no run and no sampler outlives it.
stop_all() { systemctl --user stop "${units[@]}" 2>/dev/null || true; [ -z "$sampler" ] || kill "$sampler" 2>/dev/null || true; wait; }
trap stop_all EXIT; trap 'exit 130' INT; trap 'exit 143' TERM
python3 "$KIT/machine.py" "$PERF_LABEL" > "$RUNS/$tag.machine.json"
python3 "$KIT/sample.py" "$RUNS/$tag" 0.5 "${units[@]}" > "$RUNS/$tag.sampler.log" 2>&1 & sampler=$!
sleep 1
for w in "$@"; do
  f="$RUNS/$tag-$w"
  systemd-run --user --quiet --unit="parallel-perf-$tag-$w" --collect -p MemoryMax="$mem" -p MemorySwapMax=0 --working-directory="$WORK/clone-$w" \
    --setenv=HOME="$HOME" --setenv=PATH="$PATH" --setenv=TMPDIR="$SCRATCH/perf-$w" --setenv=PYFORGE_PREFLIGHT_SCOPE="$scope" --setenv=PYFORGE_PREFLIGHT_REUSE=0 \
    bash -c "date +%s.%N > '$f.start'; pixi run --frozen -e pyforge-guild pr-preflight -- $jarg --keep-going > '$f.log' 2>&1; echo \$? > '$f.rc'; date +%s.%N > '$f.end'; cat /sys/fs/cgroup\$(cut -d: -f3 /proc/self/cgroup)/memory.peak > '$f.mempeak'"
done
for w in "$@"; do
  # An empty answer is a user manager too busy to reply, not a unit that ended.
  until [ -s "$RUNS/$tag-$w.mempeak" ] || [[ "$(systemctl --user show -P ActiveState "parallel-perf-$tag-$w")" =~ ^(inactive|failed)$ ]]; do sleep 2; done
  if [ -s "$RUNS/$tag-$w.rc" ] && [ ! -s "$RUNS/$tag-$w.mempeak" ] && [ ! -e "${PERF_PEAK_PROBE:-/sys/fs/cgroup/user.slice/memory.peak}" ]; then
    echo "$tag-$w finished, but this kernel gives no memory.peak for its unit (Linux 5.19 or newer does); stopping" >&2; exit 4
  fi
  [ -s "$RUNS/$tag-$w.mempeak" ] || dead+=" $tag-$w"
done
[ -z "$dead" ] || { echo "ended without a result:$dead; see the .log files in $RUNS" >&2; exit 5; }
kill "$sampler" 2>/dev/null || true; wait "$sampler" || true; sampler=""
python3 "$KIT/collect.py" one "$RUNS" "$tag" "$WORK" "$@" || exit 5
