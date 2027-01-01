# Shared by every script: where the kit is, where the work goes, and the checks before a timed run.
KIT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
[ "$(uname -s)" = Linux ] && command -v systemd-run >/dev/null || { echo "The timed runs need Linux with systemd (systemd-run, /proc and cgroups). This machine has none; see README, 'macOS'." >&2; exit 4; }
# The switch of Story 117.59, read from this checkout. A copy of the kit outside a checkout has no flag file and runs.
flags="$KIT/../../../src/platform/config/flags.json"
if [ -f "$flags" ] && ! python3 - "$flags" <<'PY'
import json, sys
flag = json.load(open(sys.argv[1]))["flags"].get("pyforge.steward.parallel_perf_kit", {})
sys.exit(flag.get("state") == "DISABLED" or flag.get("variants", {}).get(flag.get("defaultVariant")) is False)
PY
then echo 'the flag pyforge.steward.parallel_perf_kit is off; not starting' >&2; exit 6; fi
ROUND="$(sed -n 's/^round = "\(.*\)"/\1/p' "$KIT/inputs.toml")"
PERF_LABEL="${PERF_LABEL:-unnamed}"
WORK="${PERF_HOME:-$HOME/.cache/parallel-perf}/$ROUND"; RUNS="$WORK/runs/$PERF_LABEL"
SCRATCH="$HOME/.cache/pyforge-preflight-tmp"
ENVS="cfe pyforge-atlas pyforge-ci pyforge-core pyforge-doctor pyforge-foundry-full pyforge-guild pyforge-herald pyforge-marshal pyforge-mason pyforge-scribe pyforge-steward pyforge-testing-kit pyforge-warden site platform-ci-test platform-dev"
quiet_or_stop() {
  if pgrep -f '[p]ixi run .*pr-preflight|[-]m pyforge.steward.preflight|[p]ixi install' >/dev/null; then echo 'another preflight or install is running; not starting' >&2; exit 3; fi
  if pgrep -f '[-]m pytest|/[p]ytest' >/dev/null; then echo 'a test suite is running; not starting' >&2; exit 3; fi
}
# Free memory in bytes, less 5% for everything else on the machine.
free_memory() { awk '/^MemAvailable/ {printf "%.0f", $2 * 1024 * 0.95}' /proc/meminfo; }
# fit PEAKFILE... : how many of these runs, in this order, fit in memory at once. Beside others a run may peak a third
# higher than alone (12.0 GB against 9.0 on 2026-12-31). A run with no peak file died, and nothing after it counts.
fit() {
  local free sum=0 count=0 file; free=$(free_memory)
  for file; do
    [ -s "$file" ] || break
    sum=$((sum + $(cat "$file") * 135 / 100)); [ "$sum" -le "$free" ] || break; count=$((count + 1))
  done
  echo "$count"
}
prs() { python3 -c "import tomllib;[print(p['clone'],p['number'],p['head'],p['base']) for p in tomllib.load(open('$KIT/inputs.toml','rb'))['pr']]"; }
main_sha() { sed -n 's/^main = "\(.*\)"/\1/p' "$KIT/inputs.toml"; }
install_envs() {
  local a=() e log; log="$RUNS/install-$(basename "$1").log"; mkdir -p "$RUNS"; for e in $ENVS; do a+=(-e "$e"); done
  pixi install --frozen --manifest-path "$1/pixi.toml" "${a[@]}" > "$log" 2>&1 < /dev/null || { echo "pixi install failed in $1; see $log" >&2; return 1; }
}
