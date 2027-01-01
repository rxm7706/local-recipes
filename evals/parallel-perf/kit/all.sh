#!/usr/bin/env bash
# all.sh LABEL : the whole measurement on this machine, about 2.5 hours on an 8-core laptop. Results land in ../results/LABEL/DATE
set -euo pipefail
[[ $# = 1 && $1 =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]] || { echo 'usage: all.sh LABEL   (one word, for example framework16-performance)' >&2; exit 2; }
export PERF_LABEL=$1; . "$(dirname "${BASH_SOURCE[0]}")/lib.sh"; quiet_or_stop
out="$KIT/../results/$PERF_LABEL/$(date +%F)"
[ ! -e "$out/runs.json" ] || { echo "results/$PERF_LABEL/$(date +%F) already holds results; use another label or move them" >&2; exit 2; }
# The raw files of an earlier attempt move aside, so that none of them is counted in this one.
[ ! -d "$RUNS" ] || mv "$RUNS" "$RUNS.before-$(date +%F-%H%M%S)"
# A run that died (5) is left out and named in the summary. Anything else, such as a busy machine, ends the measurement.
go() { local rc=0; sleep 12; "$KIT/run.sh" "$@" || rc=$?; [ "$rc" = 0 ] || [ "$rc" = 5 ] || exit "$rc"; }
# at_once COUNT TAG SUFFIX SCOPE JOBS : the first COUNT clones side by side. Fewer than four get their own tag, so that
# compare.py never sets them beside four; one alone was measured already.
at_once() {
  local n=$1 tag=$2 clones=(a b c d)
  [ "$n" -ge 2 ] || { echo "$tag: skipped, because fewer than two runs fit in memory or a run alone died" | tee -a "$RUNS/skipped"; return 0; }
  [ "$n" = 4 ] || { tag="$tag-only$n"; echo "$tag: $n of 4 runs fit in memory"; }; go "$tag$3" "$4" "$5" "${clones[@]:0:n}"
}
"$KIT/setup.sh"
go warm-1 touched default d; go warm-2 touched default b; go warm-3 touched default a; go warm-4 touched default c
for r in 1 2; do go "touched-89-r$r" touched default d; go "touched-84-r$r" touched default b; go "touched-94-r$r" touched default a; go "touched-90-r$r" touched default c; done
go touched-94-jobs2 touched 2 a; go touched-94-jobs4 touched 4 a
n=$(fit "$RUNS"/touched-{94-r1-a,84-r1-b,90-r1-c,89-r1-d}.mempeak)
for r in 1 2; do at_once "$n" touched-four "-r$r" touched default; done
"$KIT/to-main.sh"
go full-jobs2 full 2 a; go full-jobs4 full 4 b
p="$RUNS/full-jobs2-a.mempeak"; at_once "$(fit "$p" "$p" "$p" "$p")" full-parallel-jobs2 "" full 2
python3 "$KIT/collect.py" all "$RUNS" "$PERF_LABEL" "$out" "$KIT/inputs.toml"
