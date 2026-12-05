#!/usr/bin/env bash
# Replay Platform CI (.github/workflows/platform-ci.yml) on this machine, so a
# Platform change is proven before it is pushed and no Actions minutes are
# spent finding out. Four stages, each one of the workflow's jobs:
#
#   test        the `checks` and `test` jobs, step for step: manage.py check,
#               ruff, ruff format, mypy, the policy suite, sqlmigrate extraction
#               (the `checks` job since Story 117.12), then the full pytest
#               suite under xdist (-n 4 --dist loadgroup, the `test` job)
#   images      the three image builds (platform, DB-GPT sidecar, mcp-host)
#   container   the `container` job's runtime smokes against the built image:
#               migrate, start, /ht/, /admin/login/, /, every static asset the
#               home page references, /api/health, /health, manage.py check in
#               the container, the non-root UID
#   promotion   the `golden-path-promotion` job: image IDs + Warden verdict (no push,
#               so no registry digest), then
#               the deploy-side verifier (informational — it refuses anything
#               but a `clean` verdict, which is the deploy gate's job)
#
#   pixi run -e pyforge-guild platform-ci-local                  # all four, docker
#   pixi run -e pyforge-guild platform-ci-local -- --test        # one stage
#   pixi run -e pyforge-guild platform-ci-local -- --images --container --engine podman
#
# Overlap: one machine-wide flock lock (PLATFORM_CI_LOCAL_LOCK, default
# /tmp/platform-ci-local.lock whatever TMPDIR is; PLATFORM_CI_LOCAL_LOCK_WAIT) so
# concurrent runs never share ports, work dir, tag or container name (Stories
# 63.7, 153.2). Set PLATFORM_CI_LOCAL_NO_LOCK=1 to skip (tests only).
#
# Services: an ephemeral PostgreSQL 17 (+pgvector) and Redis 7 from the
# platform-dev env, TCP only, on PLATFORM_CI_LOCAL_PG_PORT (15432) and
# PLATFORM_CI_LOCAL_REDIS_PORT (16379); torn down on exit. The app container
# runs with host networking and binds 8000, as the image does. Tools come from
# the pixi envs the workflow uses (platform-ci-test, platform-dev,
# pyforge-warden); docker or podman must be on the host for the images,
# container and promotion stages. The test stage builds and runs no image and
# needs no engine (Story 133.3).
#
# Keep in step with the workflow: every step name below is the workflow's own.
set -uo pipefail

ROOT="${PIXI_PROJECT_ROOT:-$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)}"
cd "$ROOT" || exit 2

python - <<'PY'
from pathlib import Path
from pyforge.steward.preflight_ci import emit_twin_banner
emit_twin_banner(Path(".").resolve(), "platform-ci-local")
PY

STAGES=()
ENGINE="${PLATFORM_CI_LOCAL_ENGINE:-docker}"
while [ $# -gt 0 ]; do
  case "$1" in
    --test|--images|--container|--promotion) STAGES+=("${1#--}") ;;
    --engine) ENGINE="$2"; shift ;;
    -h|--help) sed -n '2,29p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown argument: $1 (see --help)" >&2; exit 2 ;;
  esac
  shift
done
[ ${#STAGES[@]} -eq 0 ] && STAGES=(test images container promotion)

# Exclusive machine-wide lock so overlapping runs never share ports, work dir or
# services (steward Story 63.7). Only this shell holds the flock; children run
# with fd 9 closed (Story 89.1). A waiter that exceeds PLATFORM_CI_LOCAL_LOCK_WAIT
# exits 2 and names the live holder(s).
#
# _flock_fd9 takes the lock on fd 9 within $1 seconds: flock(1) where the host has it; where it has
# none (macOS ships no flock), the same flock(2) lock taken on the same descriptor by a helper that
# inherits fd 9 and exits. The lock belongs to the open file, so it stays with this shell, is
# released when this shell dies, and is one lock with flock(1)'s (Story 125.1).
_flock_fd9() {
  if command -v flock >/dev/null 2>&1; then
    flock -w "$1" 9
    return
  fi
  python3 -c '
import fcntl, sys, time
deadline = time.monotonic() + float(sys.argv[1])
while True:
    try:
        fcntl.flock(9, fcntl.LOCK_EX | fcntl.LOCK_NB)
    except OSError:
        if time.monotonic() >= deadline:
            sys.exit(1)
        time.sleep(0.1)
    else:
        sys.exit(0)
' "$1"
}

# The lock's path: PLATFORM_CI_LOCAL_LOCK, else one fixed path for the whole machine. Never under TMPDIR, which
# differs per caller (pr-preflight gives each lane its own), so two runs would take two locks and the second would
# stop at the port check (steward Story 153.2).
_lock_path() {
  echo "${PLATFORM_CI_LOCAL_LOCK:-/tmp/platform-ci-local.lock}"
}

# The default lock sits in /tmp, where any user can plant a symlink, so nothing here truncates or writes through one:
# a symlink at the lock's path or at its holder record is refused; the lock is opened read-write without truncation
# (`<>`, never `>`); and the holder record is written to a fresh mktemp file and renamed into place, which replaces
# a directory entry and never writes through it (in a sticky /tmp, another user's record is left as it is).
_refuse_symlinked_lock() {
  local path
  for path in "$@"; do
    if [ -L "$path" ]; then
      echo "platform-ci-local: ${path} is a symlink; refusing to open it (remove it, or set PLATFORM_CI_LOCAL_LOCK)" >&2
      exit 2
    fi
  done
}

_write_holder_record() {
  local lock_meta="$1" record
  record="$(mktemp "${lock_meta}.XXXXXX" 2>/dev/null)" || return 0
  {
    echo "pid=$$"
    echo "checkout=$ROOT"
    echo "stages=${STAGES[*]}"
    echo "started=$(date -Iseconds 2>/dev/null || date -u +%Y-%m-%dT%H:%M:%SZ)"
  } >"$record"
  chmod a+r "$record" 2>/dev/null
  mv -f "$record" "$lock_meta" 2>/dev/null || rm -f "$record"
}

acquire_run_lock() {
  [ "${PLATFORM_CI_LOCAL_NO_LOCK:-0}" = 1 ] && return 0
  local lock_file
  lock_file="$(_lock_path)"
  local lock_meta="${lock_file}.holder"
  local wait_sec="${PLATFORM_CI_LOCAL_LOCK_WAIT:-7200}"
  local saved_umask
  mkdir -p "$(dirname "$lock_file")"
  _refuse_symlinked_lock "$lock_file" "$lock_meta"
  # Created writable by every user (the ports it guards are the machine's), opened without truncation. A host that
  # protects /tmp (fs.protected_regular) will not let one user open another's lock there: that, or a lock this user
  # cannot write, is refused at once by name rather than read as a lock held past its wait.
  saved_umask="$(umask)"
  umask 0
  if ! { exec 9<>"$lock_file"; } 2>/dev/null; then
    umask "$saved_umask"
    echo "platform-ci-local: cannot open the lock ${lock_file} for reading and writing (another user's lock, or a protected /tmp); set PLATFORM_CI_LOCAL_LOCK to a path you own" >&2
    exit 2
  fi
  umask "$saved_umask"
  if ! _flock_fd9 "$wait_sec"; then
    # Close the lock fd first, so the holder scan never lists this waiter or its
    # own helpers (Story 101.1).
    exec 9>&-
    echo "platform-ci-local: lock held longer than ${wait_sec}s — not starting services" >&2
    _report_lock_contention "$lock_file" "$lock_meta" >&2
    exit 2
  fi
  _write_holder_record "$lock_meta"
}

_report_lock_contention() {
  local lock_file="$1" lock_meta="$2"
  local recorded_pid="" line holders hp among=0
  if [ -f "$lock_meta" ]; then
    while IFS= read -r line; do
      case "$line" in pid=*) recorded_pid="${line#pid=}" ;; esac
    done <"$lock_meta"
  fi
  # One scan per report (Story 101.1): the listing and the live-record check read it.
  holders="$(_pids_holding_path "$lock_file")"
  echo "processes holding ${lock_file}:" >&2
  for hp in $holders; do
    printf '  pid=%s cmdline=%s\n' "$hp" "$(_proc_cmdline "$hp")" >&2
    [ "$hp" = "$recorded_pid" ] && among=1
  done
  if [ -n "$recorded_pid" ] && kill -0 "$recorded_pid" 2>/dev/null; then
    if [ "$among" = 1 ]; then
      echo "holder (from ${lock_meta}):" >&2
      cat "$lock_meta" >&2
      return 0
    fi
  fi
  if [ -n "$recorded_pid" ]; then
    echo "holder record stale (pid ${recorded_pid} not running):" >&2
    [ -f "$lock_meta" ] && cat "$lock_meta" >&2
  elif [ -f "$lock_meta" ]; then
    echo "holder (from ${lock_meta}):" >&2
    cat "$lock_meta" >&2
  else
    echo "holder: (no metadata file at ${lock_meta})" >&2
  fi
}

# A process's command line: /proc where the host has one, ps where it has none (Story 125.1).
_proc_cmdline() {
  if [ ! -d /proc/self ]; then
    ps -o command= -p "$1" 2>/dev/null || true
    return 0
  fi
  [ -r "/proc/$1/cmdline" ] || return 0
  tr '\0' ' ' <"/proc/$1/cmdline" 2>/dev/null || true
}

_pid_alive() {
  kill -0 "$1" 2>/dev/null
}

# Every process with a descriptor open on $1: one pid per line, sorted, unique.
# fuser when present; otherwise one pass over /proc/<pid>/fd with bash's own -ef
# test (same device and inode), which forks nothing per descriptor. A readlink
# per descriptor took 110 s at 6,549 processes (Story 101.1).
_pids_holding_path() {
  local target="$1" fd
  if command -v fuser >/dev/null 2>&1; then
    fuser "$target" 2>/dev/null | tr -s ' \n' '\n' | sed '/^$/d' | sort -un
    return
  fi
  for fd in /proc/[0-9]*/fd/*; do
    [ "$fd" -ef "$target" ] || continue
    fd="${fd#/proc/}"
    echo "${fd%%/*}"
  done | sort -un
}

_wait_pid_exit() {
  local pid="$1" i max="${2:-30}"
  for i in $(seq 1 "$max"); do
    _pid_alive "$pid" || return 0
    sleep 0.2
  done
  if _pid_alive "$pid"; then
    return 1
  fi
  return 0
}

# The pid listening on TCP port $1: ss where the host has it, lsof where it has none (Story 125.1).
_listener_on_port() {
  local port="$1" line pid
  if ! command -v ss >/dev/null 2>&1; then
    pid="$(lsof -nP -iTCP:"$port" -sTCP:LISTEN -t 2>/dev/null | head -1)"
    [ -n "$pid" ] || return 1
    echo "$pid"
    return 0
  fi
  while IFS= read -r line; do
    case "$line" in
      *":${port} "*) ;;
      *) continue ;;
    esac
    if [[ "$line" =~ pid=([0-9]+) ]]; then
      echo "${BASH_REMATCH[1]}"
      return 0
    fi
  done < <(ss -ltnp 2>/dev/null || true)
  return 1
}

# Whether TCP port $1 has a listener. ss where the host has it: the check the container stage has always
# made, which needs no pid and so also sees another user's listener. _listener_on_port's lsof where the
# host has no ss (Story 126.3). The listing is read whole and matched in bash, with no pipeline: under pipefail
# `ss | grep -q` exited 141 when grep stopped at the port's line while ss was still writing, and read a bound port
# as free (steward Story 66.3). A failed ss still reads as free, as the pipeline did.
_port_is_bound() {
  local port="$1" listing
  if command -v ss >/dev/null 2>&1; then
    listing="$(ss -ltn 2>/dev/null)" || return 1
    [[ $listing == *":${port} "* ]]
    return
  fi
  _listener_on_port "$port" >/dev/null
}

# Archive the NUL-separated paths on stdin to stdout, passing over a path that is listed but gone (a file
# deleted and not yet staged). GNU tar does that itself with --ignore-failed-read; a tar with no such
# option (bsdtar, which macOS ships) stops on the first missing path, so the list is filtered to the
# paths that exist before it reaches tar (Story 126.3).
_tar_listed_paths() {
  local path
  case "$(tar --version 2>/dev/null)" in
    *'GNU tar'*)
      tar --null -T - -cf - --ignore-failed-read 2>/dev/null
      return
      ;;
  esac
  while IFS= read -r -d '' path; do
    if [ -e "$path" ] || [ -L "$path" ]; then printf '%s\0' "$path"; fi
  done | tar --null -T - -cf - 2>/dev/null
}

_refuse_port_in_use() {
  local port="$1" name="$2" pid cmd scratch
  pid="$(_listener_on_port "$port")" || return 0
  cmd="$(_proc_cmdline "$pid")"
  # Story 156.4: a Postgres an older preflight's run of this script left on the port is reclaimed, never by its port
  # alone: _is_leftover_preflight_postgres proves it from its data directory, its owner and the live processes.
  if [ "$name" = postgresql ] && scratch="$(_is_leftover_preflight_postgres "$pid" "$port")"; then
    echo "platform-ci-local: reclaiming postgres pid ${pid} on port ${port}, left by an older preflight under ${scratch}" >&2
    kill -INT "$pid" 2>/dev/null || true
    if ! _wait_pid_exit "$pid" 150; then
      kill -KILL "$pid" 2>/dev/null || true
      _wait_pid_exit "$pid" 25 || true
    fi
    pid="$(_listener_on_port "$port")" || return 0
    cmd="$(_proc_cmdline "$pid")"
  fi
  echo "platform-ci-local: ${name} port ${port} in use by pid ${pid} (${cmd}) — not starting services" >&2
  exit 2
}

# The innermost pyforge-preflight-* directory $1 lies under (preflight.py's SCRATCH_DIR_PREFIX), skipping the
# on-disk scratch parent ~/.cache/pyforge-preflight-tmp itself; nothing when it lies under none.
_preflight_scratch_of() {
  local IFS=/ part acc="" found="" parts
  read -ra parts <<<"$1"
  for part in "${parts[@]}"; do
    [ -n "$part" ] || continue
    acc="$acc/$part"
    case "$part" in
      pyforge-preflight-tmp) ;;
      pyforge-preflight-?*) found="$acc" ;;
    esac
  done
  [ -n "$found" ] || return 1
  echo "$found"
}

# Story 156.4 (spec-pyforge-steward CAP-175): whether pid $1, listening on port $2, is a Postgres an older preflight's
# run of this script left behind; on yes, prints that preflight's scratch directory. Every condition holds:
#   - the port is not 5433, scribe's shared cluster, which is never touched;
#   - this run holds the machine-wide lock, so no other run of this script is live (never under NO_LOCK);
#   - the process, and its scratch directory while it exists, belong to this user; its command line is a postgres
#     with a -D;
#   - that -D lies under a pyforge-preflight-* directory whose parent is a root a preflight scratch goes under
#     (/tmp, TMPDIR, ~/.cache/pyforge-preflight-tmp, or the parent of the scratch this run itself lies under);
#   - no live process of this user but a postgres or a redis-server has its working directory or TMPDIR under it.
# It reads /proc; a host without it answers no, and the port is refused as before.
_is_leftover_preflight_postgres() {
  local pid="$1" port="$2" cmd data scratch parent own root ok=""
  [ "$port" = 5433 ] && return 1
  [ "${PLATFORM_CI_LOCAL_NO_LOCK:-0}" = 1 ] && return 1
  [ -d "/proc/$pid" ] || return 1
  [ "$(stat -c %u "/proc/$pid" 2>/dev/null)" = "$(id -u)" ] || return 1
  cmd="$(_proc_cmdline "$pid")"
  [[ "$cmd" == *postgres* ]] || return 1
  [[ "$cmd" =~ (^|[[:space:]])-D[[:space:]]*([^[:space:]]+) ]] || return 1
  data="${BASH_REMATCH[2]}"
  scratch="$(_preflight_scratch_of "$data")" || return 1
  parent="${scratch%/*}"
  own="$(_preflight_scratch_of "$WORK" 2>/dev/null || true)"
  for root in /tmp "${TMPDIR:-/tmp}" "$HOME/.cache/pyforge-preflight-tmp" "${own%/*}"; do
    [ -n "$root" ] && [ "${root%/}" = "$parent" ] && ok=yes
  done
  [ -n "$ok" ] || return 1
  [ "$scratch" != "$own" ] || return 1
  # The scratch directory, while it is still there, is this user's too (a preflight removes it after a green run).
  if [ -e "$scratch" ]; then [ "$(stat -c %u "$scratch" 2>/dev/null)" = "$(id -u)" ] || return 1; fi
  python3 - "$scratch" "$(id -u)" <<'PY' || return 1
import os, sys
root, uid = sys.argv[1].rstrip("/") + "/", int(sys.argv[2])
for entry in os.listdir("/proc"):
    if not entry.isdigit():
        continue
    base = f"/proc/{entry}"
    try:
        if os.stat(base).st_uid != uid:
            continue
        with open(f"{base}/cmdline", "rb") as handle:
            cmd = handle.read().replace(b"\0", b" ")
        if b"postgres" in cmd or b"redis-server" in cmd:
            continue
        with open(f"{base}/environ", "rb") as handle:
            env = handle.read().split(b"\0")
        cwd = os.readlink(f"{base}/cwd")
    except OSError:
        continue
    tmp = next((item[7:].decode(errors="replace") for item in env if item.startswith(b"TMPDIR=")), "")
    if (tmp + "/").startswith(root) or (cwd + "/").startswith(root):
        sys.exit(1)  # a live process still names the scratch
sys.exit(0)
PY
  echo "$scratch"
}

_postmaster_pid() {
  [ -f "$WORK/pg/postmaster.pid" ] || return 1
  head -1 "$WORK/pg/postmaster.pid"
}

_is_our_postgres() {
  local pid="$1" cmd pgdir
  pgdir="$WORK/pg"
  _pid_alive "$pid" || return 1
  cmd="$(_proc_cmdline "$pid")"
  [[ "$cmd" == *postgres* ]] && [[ "$cmd" == *"-D"*"${pgdir}"* ]]
}

_is_our_redis() {
  local pid="$1" cmd
  _pid_alive "$pid" || return 1
  cmd="$(_proc_cmdline "$pid")"
  [[ "$cmd" == *redis-server* ]]
}

stop_services() {
  local pid pgdir="$WORK/pg"
  # No engine on the host means no app container to remove (Story 133.3).
  if command -v "$ENGINE" >/dev/null 2>&1; then
    "$ENGINE" rm -f "$APP" 9>&- >/dev/null 2>&1 || true
  fi
  if [ -f "$WORK/redis.pid" ]; then
    pid="$(cat "$WORK/redis.pid" 2>/dev/null || true)"
    if [ -n "$pid" ] && _is_our_redis "$pid"; then
      echo "platform-ci-local: stopping redis (pid ${pid})" >&2
      kill "$pid" 2>/dev/null || true
      if ! _wait_pid_exit "$pid" 30; then
        echo "platform-ci-local: redis pid ${pid} did not exit within wait bound" >&2
      fi
    fi
    rm -f "$WORK/redis.pid"
  fi
  if [ -d "$pgdir" ]; then
    pid="$(_postmaster_pid 2>/dev/null || true)"
    if [ -n "$pid" ] && _is_our_postgres "$pid"; then
      echo "platform-ci-local: stopping postgres (pid ${pid})" >&2
      "$DEV/pg_ctl" -D "$pgdir" stop -m fast 9>&- >/dev/null 2>&1 || true
      if ! _wait_pid_exit "$pid" 60; then
        echo "platform-ci-local: postgres pid ${pid} did not exit within wait bound" >&2
      fi
    elif [ -n "$pid" ]; then
      rm -f "$pgdir/postmaster.pid"
    fi
  fi
}

run_platform_ci_local() {
  PG_PORT="${PLATFORM_CI_LOCAL_PG_PORT:-15432}"
  REDIS_PORT="${PLATFORM_CI_LOCAL_REDIS_PORT:-16379}"
  APP_PORT=8000
  TAG="${PLATFORM_CI_LOCAL_TAG:-ci-local}"
  WORK="${PLATFORM_CI_LOCAL_WORK:-${TMPDIR:-/tmp}/platform-ci-local}"
  CIT="$ROOT/.pixi/envs/platform-ci-test/bin"
  DEV="$ROOT/.pixi/envs/platform-dev/bin"
  WRD="$ROOT/.pixi/envs/pyforge-warden/bin"
  APP="platform-ci-app-$TAG"
  RESULTS="$WORK/results.tsv"

  mkdir -p "$WORK"
  : >"$RESULTS"

  step() {
    local stage="$1" name="$2" log; shift 2
    log="$WORK/$(echo "$stage-$name" | tr -c 'A-Za-z0-9._-' '_').log"
    printf '\n== [%s] %s\n' "$stage" "$name"
    if "$@" 9>&- >"$log" 2>&1; then
      printf 'PASS\t%s\t%s\n' "$stage" "$name" >>"$RESULTS"; tail -2 "$log"; return 0
    fi
    printf 'FAIL\t%s\t%s\n' "$stage" "$name" >>"$RESULTS"
    echo "FAIL — last 25 lines of $log:"; tail -25 "$log"; return 1
  }

  _pixi_env_lock_hash() {
    local pixi_env="$1"
    local record="$ROOT/.pixi/envs/$pixi_env/conda-meta/pixi"
    if [ ! -f "$record" ]; then
      echo ""
      return 0
    fi
    python3 -c 'import json,sys; p=sys.argv[1]; d=json.load(open(p,encoding="utf-8")); print(d.get("environment_lock_file_hash","") if isinstance(d,dict) else "")' "$record" 2>/dev/null || echo ""
  }

  _envs_for_stages() {
    local need=() s e ordered=(platform-ci-test platform-dev pyforge-warden)
    for s in "${STAGES[@]}"; do
      case "$s" in
        test) need+=(platform-ci-test platform-dev) ;;
        container) need+=(platform-dev) ;;
        promotion) need+=(platform-ci-test pyforge-warden) ;;
        images) ;;
      esac
    done
    for e in "${ordered[@]}"; do
      local n found=0
      for n in "${need[@]}"; do
        [ "$n" = "$e" ] && found=1 && break
      done
      [ "$found" = 1 ] && echo "$e"
    done
  }

  _stages_use_engine() {
    local s
    for s in "${STAGES[@]}"; do
      case "$s" in images|container|promotion) return 0 ;; esac
    done
    return 1
  }

  ensure_envs() {
    local e before after state sync_log rc
    while IFS= read -r e; do
      [ -n "$e" ] || continue
      sync_log="$WORK/env-sync-$e.log"
      before="$(_pixi_env_lock_hash "$e")"
      if ! pixi install --frozen --manifest-path "$ROOT/pixi.toml" -e "$e" 9>&- >"$sync_log" 2>&1; then
        rc=$?
        echo "platform-ci-local: pixi install --frozen failed for ${e} (exit ${rc})" >&2
        echo "last 25 lines of ${sync_log}:" >&2
        tail -25 "$sync_log" >&2
        exit 2
      fi
      after="$(_pixi_env_lock_hash "$e")"
      if [ -z "$before" ]; then
        state=installed
      elif [ -z "$after" ]; then
        state=checked
      elif [ "$before" != "$after" ]; then
        state=synced
      else
        state=current
      fi
      echo "env ${e}: ${state}"
      printf 'INFO\tenv\t%s: %s\n' "$e" "$state" >>"$RESULTS"
    done < <(_envs_for_stages)
    # Only a stage that builds or runs an image needs the engine; the test stage does neither (Story 133.3).
    if _stages_use_engine; then
      command -v "$ENGINE" >/dev/null 2>&1 || { echo "$ENGINE is not on PATH" >&2; exit 2; }
    fi
  }

  start_services() {
    local pgdata="$WORK/pg" i
    stop_services
    _refuse_port_in_use "$PG_PORT" "postgresql"
    _refuse_port_in_use "$REDIS_PORT" "redis"
    rm -rf "$pgdata" "$WORK/redis"; mkdir -p "$WORK/redis"
    # The encoding and locale are named, never left to the host: under a C locale a bare initdb builds an
    # SQL_ASCII cluster, which refuses the Unicode escapes the policy suite sends (Story 133.3).
    "$DEV/initdb" -D "$pgdata" -U postgres --auth=trust -E UTF8 --locale=C 9>&- >"$WORK/initdb.log" 2>&1
    "$DEV/pg_ctl" -D "$pgdata" -l "$WORK/pg.log" -w \
      -o "-c unix_socket_directories='' -h 127.0.0.1 -p $PG_PORT" start 9>&- >/dev/null
    for i in $(seq 1 30); do
      "$DEV/pg_isready" -h 127.0.0.1 -p "$PG_PORT" -U postgres 9>&- >/dev/null 2>&1 && break; sleep 1
    done
    "$DEV/psql" -h 127.0.0.1 -p "$PG_PORT" -U postgres -qc "CREATE DATABASE platform;" 9>&- >/dev/null
    "$DEV/psql" -h 127.0.0.1 -p "$PG_PORT" -U postgres -d platform -qc "CREATE EXTENSION IF NOT EXISTS vector;" 9>&- >/dev/null
    "$DEV/redis-server" --port "$REDIS_PORT" --dir "$WORK/redis" --save "" --appendonly no \
      --daemonize yes --logfile "$WORK/redis.log" --pidfile "$WORK/redis.pid" 9>&- >/dev/null
    echo "services: postgres 127.0.0.1:$PG_PORT, redis 127.0.0.1:$REDIS_PORT (work dir $WORK)"
  }

  trap stop_services EXIT

  stage_test() {
    export DATABASE_URL="postgres://postgres:platform@localhost:$PG_PORT/platform"
    export REDIS_URL="redis://localhost:$REDIS_PORT/0"
    export PATH="$CIT:$DEV:$PATH"
    local py=(env -u PYTHONSAFEPATH python)
    pushd src/platform >/dev/null || exit 2
    step test "Django system checks (PostgreSQL + Redis, no other backing service)" "${py[@]}" manage.py check &&
    step test "Ruff" "$CIT/ruff" check . &&
    step test "Ruff format" "$CIT/ruff" format --check . &&
    step test "Mypy" env -u PYTHONSAFEPATH "$CIT/mypy" platformapp config tests &&
    step test "Policy suite" "${py[@]}" -m pytest tests/policy -q -p no:cacheprovider &&
    step test "sqlmigrate extraction" "${py[@]}" -m db.sqlmigrate_extraction &&
    step test "Full test suite (platformapp app tests, the ASGI seam, and the import boundary)" \
      "${py[@]}" -m pytest -q -p no:cacheprovider -n 4 --dist loadgroup
    popd >/dev/null || exit 2
  }

  export_context() {
    local ctx="$WORK/context"
    rm -rf "$ctx"; mkdir -p "$ctx"
    git ls-files -z --cached --others --exclude-standard -- . ':!recipes' \
      | _tar_listed_paths | tar -xf - -C "$ctx"
    echo "context: $(find "$ctx" -type f | wc -l) files under $ctx"
  }

  stage_images() {
    export_context
    local ctx="$WORK/context"
    step images "Build image ($ENGINE) platform" "$ENGINE" build -f "$ctx/src/platform/Containerfile" -t "platform:$TAG" "$ctx" &&
    step images "Build DB-GPT sidecar image ($ENGINE)" "$ENGINE" build -f "$ctx/src/platform/compose/dbgpt/Containerfile" -t "platform-dbgpt-sidecar:$TAG" "$ctx" &&
    step images "Build mcp-host sidecar image ($ENGINE)" "$ENGINE" build -f "$ctx/src/platform/compose/mcp-host/Containerfile" -t "platform-mcp-host:$TAG" "$ctx"
  }

  http_code() { curl -s -o "${2:-/dev/null}" -w '%{http_code}' "http://localhost:$APP_PORT$1" || true; }
  expect_code() {
    local code; code="$(http_code "$1")"; echo "$1 -> $code"; [ "$code" = "$2" ]
  }
  poll_ht() {
    local i code
    for i in $(seq 1 60); do code="$(http_code /ht/)"; [ "$code" = "200" ] && { echo "/ht/ -> 200 after $((i * 2))s"; return 0; }; sleep 2; done
    echo "/ht/ never returned 200 (last: $code)"; "$ENGINE" logs "$APP" 2>&1 | tail -30; return 1
  }
  static_assets() {
    local u c bad=0
    http_code / "$WORK/home.html" >/dev/null
    while read -r u; do
      c="$(http_code "$u")"; [ "$c" = "200" ] || { echo "NOT 200: $u -> $c"; bad=1; }
    done < <(grep -o -E '(href|src)="/static/[^"]+"' "$WORK/home.html" | sed -E 's/^[a-z]+="//; s/"$//' | sort -u)
    echo "$(grep -c -o -E '(href|src)="/static/' "$WORK/home.html") static references checked"; return $bad
  }
  non_root() {
    local uid gid; uid="$("$ENGINE" run --rm --entrypoint id "platform:$TAG" -u)"; gid="$("$ENGINE" run --rm --entrypoint id "platform:$TAG" -g)"
    echo "uid=$uid gid=$gid"; [ "$uid" != "0" ] && [ "$gid" = "0" ]
  }
  langflow_superuser_login() {
    local code body
    code="$(curl -s -o "$WORK/langflow-login.json" -w '%{http_code}' -X POST "http://localhost:$APP_PORT/langflow/api/v1/login" \
      -d 'username=langflow&password=ci-placeholder-not-a-real-secret' || true)"
    echo "POST /langflow/api/v1/login -> $code"
    [ "$code" = "200" ] || { cat "$WORK/langflow-login.json" 2>/dev/null; return 1; }
    body="$(cat "$WORK/langflow-login.json")"
    case "$body" in *'"access_token"'*) return 0 ;; *) echo "missing access_token: $body"; return 1 ;; esac
  }

  stage_container() {
    local common=(-e DJANGO_SECRET_KEY=ci-placeholder-not-a-real-secret -e DJANGO_ADMIN_URL=admin/
      -e COMPONENT_RUNTIME=local -e DATABASE_URL="postgres://postgres:platform@127.0.0.1:$PG_PORT/platform"
      -e REDIS_URL="redis://127.0.0.1:$REDIS_PORT/0")
    if _port_is_bound "$APP_PORT"; then echo "port $APP_PORT is busy; the image binds it" >&2; return 1; fi
    "$ENGINE" rm -f "$APP" >/dev/null 2>&1 || true
    step container "Migrate the database (the image's CMD deliberately doesn't)" \
      "$ENGINE" run --rm --network host "${common[@]}" "platform:$TAG" python manage.py migrate --noinput &&
    step container "Run platform container ($ENGINE)" "$ENGINE" run -d --name "$APP" --network host "${common[@]}" \
      -e DJANGO_ALLOWED_HOSTS=localhost,127.0.0.1 -e DJANGO_SECURE_SSL_REDIRECT=False \
      -e LANGFLOW_SUPERUSER_PASSWORD=ci-placeholder-not-a-real-secret "platform:$TAG" &&
    step container "Poll /ht/ for 200" poll_ht &&
    step container "Smoke-test an ORM-backed page (proves migrations ran)" expect_code /admin/login/ 200 &&
    step container "Smoke-test a real template page (static manifest + offline compression)" expect_code / 200 &&
    step container "Fetch every static asset the home page references" static_assets &&
    step container "Smoke-test the FastAPI seam (/api/, the other half of the ASGI dispatcher)" expect_code /api/health 200 &&
    step container "Smoke-test the Langflow mount (bare /health, unchanged forward per AD-4)" expect_code /health 200 &&
    step container "Smoke-test Langflow auto-login is refused (/langflow/api/v1/auto_login)" expect_code /langflow/api/v1/auto_login 403 &&
    step container "Smoke-test Langflow credentialed superuser login (/langflow/api/v1/login)" langflow_superuser_login &&
    step container "manage.py check inside the running container" "$ENGINE" exec "$APP" /app/entrypoint.sh python manage.py check &&
    step container "Confirm non-root UID (arbitrary uid honored)" non_root
    local rc=$?
    "$ENGINE" rm -f "$APP" >/dev/null 2>&1 || true
    return $rc
  }

  stage_promotion() {
    local out="$WORK/golden-path-promotion.json" i1 i2 i3
    export PATH="$WRD:$PATH"
    PLATFORM_REF="platform:$TAG" SIDECAR_REF="platform-dbgpt-sidecar:$TAG" MCP_HOST_REF="platform-mcp-host:$TAG" OUT="$out" \
      step promotion "Record image IDs + Warden verdict (golden-path promotion; nothing is pushed here)" bash scripts/platform-golden-path-promotion.sh || return 1
    "$CIT/python" - "$out" <<'PY'
import json, sys
p = json.load(open(sys.argv[1], encoding="utf-8"))
print(f"warden_status={p['warden_status']} warden_exit_code={p['warden_exit_code']} inventory={p['warden'].get('inventory_count')}")
PY
    # This stage pushes nothing, so the artifact records no registry digest: the verifier is handed
    # the image IDs, as image IDs (Story 134.1).
    i1="$("$ENGINE" inspect --format='{{.Id}}' "platform:$TAG")"; i2="$("$ENGINE" inspect --format='{{.Id}}' "platform-dbgpt-sidecar:$TAG")"; i3="$("$ENGINE" inspect --format='{{.Id}}' "platform-mcp-host:$TAG")"
    echo; echo "== [promotion] deploy-side verifier (informational: platform-deploy's gate, refuses any verdict but clean)"
    if PROMOTION_JSON="$out" PLATFORM_IMAGE_ID="$i1" SIDECAR_IMAGE_ID="$i2" MCP_HOST_IMAGE_ID="$i3" "$CIT/python" scripts/platform-deploy-verify-promotion.py; then
      printf 'INFO\tpromotion\tdeploy verifier: clean, image IDs match (a registry deploy also needs a pushed digest)\n' >>"$RESULTS"
    else
      printf 'INFO\tpromotion\tdeploy verifier: refused (see its error above) — deploy promotes clean only (Story 12.1)\n' >>"$RESULTS"
    fi
  }

  ensure_envs
  needs_services=0
  for s in "${STAGES[@]}"; do case "$s" in test|container) needs_services=1 ;; esac; done
  [ "$needs_services" = 1 ] && start_services
  for s in "${STAGES[@]}"; do "stage_$s" || true; done

  echo; echo "===== platform-ci-local summary ($ENGINE, tag $TAG) ====="
  column -t -s $'\t' "$RESULTS" 2>/dev/null || cat "$RESULTS"
  if grep -q '^FAIL' "$RESULTS"; then echo "RESULT: FAIL (logs under $WORK)"; exit 1; fi
  echo "RESULT: PASS (logs under $WORK)"
  exit 0
}

acquire_run_lock
# bash before 4 (macOS ships 3.2 as /bin/bash) leaves the copy of fd 9 it saves across a redirected
# function call open in every child, as fd 10: a killed run's services then kept the lock. On that
# bash the function runs without the redirect, and the commands it starts close fd 9 themselves
# (Story 125.1).
if [ "${BASH_VERSINFO[0]}" -ge 4 ]; then
  run_platform_ci_local 9>&-
else
  run_platform_ci_local
fi
