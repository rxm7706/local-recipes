#!/usr/bin/env bash
# pre-push hook: no push leaves the machine before `pr-preflight` is green
# (steward Story 66.2, STEWRD-CAP-154). Observed evidence:
# 2026-09-20, PR #1551 pushed after `pyforge-station-tests` + `detectors-ci`
# and went red on the touched-module coverage floor `pr-preflight` covers.
#
# The opt-out is explicit and journaled, never silent (Story 241.4, STEWRD-CAP-218):
#   PYFORGE_PREFLIGHT=off git push ...
#   PYFORGE_PREFLIGHT_SKIP=1 git push ...   # alias of off
# appends timestamp, the pushed ref(s) and sha(s), and the reason
# ($PYFORGE_PREFLIGHT_SKIP_REASON) to .steward/preflight-skips.log (gitignored) and lets
# the push through. Behind pyforge.steward.gate.pre_push (on by default): unset
# PYFORGE_PREFLIGHT runs the touched scope; full runs the full scope; any other
# value refuses the push. Off, the hook runs as before: full unless
# PYFORGE_PREFLIGHT_SCOPE is set, and a scope below full is journaled.
# Automatic, journaled skips: branch deletes, `dispatch/*` branches, and
# a push proved tag-only under `refs/tags/preserve/` or `refs/tags/archive/` (Story 85.3,
# CAP-165). In the pre-commit form the pushing tool sets PYFORGE_PREFLIGHT_PRESERVE_TAGS_PROOF=1
# (pyforge.core.preserve_refs, marshal Story 87.15) -- never inferred from the first ref alone.
# Every journal line names the pushed ref(s) and sha(s) (Story 68.2).
set -euo pipefail

repo_root="$(git rev-parse --show-toplevel)"
cd "$repo_root"
branch="$(git rev-parse --abbrev-ref HEAD)"
head_sha="$(git rev-parse --short HEAD)"

# Which refs are being pushed. Under pre-commit a pre-push hook gets NO stdin -- pre-commit
# consumes it and exposes the refs as PRE_COMMIT_REMOTE_BRANCH (refs/heads/...), PRE_COMMIT_TO_REF
# (the local sha; all zeros for a delete) and PRE_COMMIT_FROM_REF. Run bare by git, the same facts
# arrive on stdin as `<local ref> <local sha> <remote ref> <remote sha>` lines. Read both; the two
# skips below never fired on the first live pushes (2026-09-20) because only stdin was read.
stdin_refs=""
remote_ref="${PRE_COMMIT_REMOTE_BRANCH:-}"
local_sha="${PRE_COMMIT_TO_REF:-}"
if [ -z "$remote_ref" ]; then
  stdin_refs="$(cat 2>/dev/null || true)"
  if [ -n "$stdin_refs" ]; then
    remote_ref="$(printf '%s\n' "$stdin_refs" | awk '{print $3}' | paste -sd' ' -)"
    local_sha="$(printf '%s\n' "$stdin_refs" | awk '{print $2}' | paste -sd' ' -)"
  fi
fi

# Every skip is journaled with WHAT was pushed -- the remote ref(s) and local sha(s) -- falling back
# to the checked-out branch and HEAD only when no ref information arrived (Story 68.2, CAP-156;
# the journal used to record the checked-out branch, e.g. `main` for eight `loop/*` pushes).
journal_skip() {
  local refs="${remote_ref:-$branch}" shas=""
  local s
  for s in $local_sha; do shas="${shas:+$shas }${s:0:10}"; done
  mkdir -p .steward
  printf '%s\t%s\t%s\t%s\n' "$(date -u +%Y-%m-%dT%H:%M:%SZ)" "$refs" "${shas:-$head_sha}" "$1" >> .steward/preflight-skips.log
}

# True when $1 holds at least one word and every word matches the extended regex $2. A bash loop, never
# `! printf '%s\n' $words | grep -qvE ...`: under pipefail that pipeline exits 141 when grep stops at its first
# match while printf is still writing, and `!` read the 141 as "every word matched" -- a push of branches was
# skipped as a delete or a `dispatch/*` push (steward Story 66.3, CAP-154; a full preflight under load, 2026-12-05).
_every_word_matches() {
  local -a words
  local word
  # -d '': read every line of $1, not only the first; read then reports end of input, which is not a failure here.
  read -ra words -d '' <<< "$1" || true
  [ "${#words[@]}" -gt 0 ] || return 1
  for word in "${words[@]}"; do
    [[ $word =~ $2 ]] || return 1
  done
  return 0
}

# A branch delete (`git push --delete`, local sha all zeros) pushes no commits: nothing to preflight.
if [ -n "$local_sha" ] && _every_word_matches "$local_sha" '^0+$'; then
  journal_skip "branch delete: nothing to preflight"
  echo "[pre-push] branch delete -- nothing to preflight (journaled)" >&2
  exit 0
fi

# A `dispatch/*` branch is the marshal supervisor's: it pushes `wip:` auto-checkpoints every few
# minutes and its landing is gated by the station's verify_commands, the S-13.7 guard and CI --
# a full preflight per checkpoint would stall every drain. Skipped, journaled, never silent.
if [ -n "$remote_ref" ] && _every_word_matches "$remote_ref" '^refs/heads/dispatch/'; then
  journal_skip "dispatch/* branch: supervisor-gated"
  echo "[pre-push] dispatch/* branch -- pr-preflight left to the supervisor gate and CI (journaled)" >&2
  exit 0
fi

_is_preserve_or_archive_tag() {
  # case globs do not match `/` in nested tag names (bash pathname rules).
  printf '%s\n' "$1" | grep -qxE 'refs/tags/preserve/.+|refs/tags/archive/.+'
}

_nonzero_sha() {
  [ -n "$1" ] && printf '%s\n' "$1" | grep -qvE '^0+$'
}

# Bare-git form: every stdin line must name a preserve/archive tag with a non-zero local sha.
_stdin_is_tag_only_preserve_archive() {
  [ -n "$stdin_refs" ] || return 1
  local line loc_ref loc_sha rem_ref rem_sha
  while IFS= read -r line; do
    [ -z "$line" ] && continue
    loc_ref="$(printf '%s\n' "$line" | awk '{print $1}')"
    loc_sha="$(printf '%s\n' "$line" | awk '{print $2}')"
    rem_ref="$(printf '%s\n' "$line" | awk '{print $3}')"
    rem_sha="$(printf '%s\n' "$line" | awk '{print $4}')"
    _is_preserve_or_archive_tag "$rem_ref" || return 1
    _nonzero_sha "$loc_sha" || return 1
  done <<EOF
$stdin_refs
EOF
  return 0
}

# Pre-commit form: skip only when the tool supplied proof -- not when the first ref alone looks like a tag.
_precommit_has_proven_preserve_archive_push() {
  [ "${PYFORGE_PREFLIGHT_PRESERVE_TAGS_PROOF:-}" = "1" ] || return 1
  _is_preserve_or_archive_tag "$remote_ref" || return 1
  _nonzero_sha "$local_sha" || return 1
  return 0
}

if [ -z "${PRE_COMMIT_REMOTE_BRANCH:-}" ] && _stdin_is_tag_only_preserve_archive; then
  journal_skip "preserve/archive tag-only push"
  echo "[pre-push] preserve/archive tag-only push -- pr-preflight skipped (journaled)" >&2
  exit 0
fi

if [ -n "${PRE_COMMIT_REMOTE_BRANCH:-}" ] && _precommit_has_proven_preserve_archive_push; then
  journal_skip "preserve/archive tag-only push"
  echo "[pre-push] preserve/archive tag-only push -- pr-preflight skipped (journaled)" >&2
  exit 0
fi

# No "nothing new" skip lives here (Story 68.2 review 1): under pre-commit this hook sees only the
# FIRST ref of a multi-ref push, so it cannot prove what the others carry. A tool that proves a
# push carries nothing new -- `marshal refresh` fast-forwarding a loop home to origin/main -- sets
# the journaled opt-out below with that proof as its reason (marshal Story 57.1).
if [ "${PYFORGE_PREFLIGHT_SKIP:-}" = "1" ]; then
  journal_skip "${PYFORGE_PREFLIGHT_SKIP_REASON:-no reason given}"
  echo "[pre-push] pr-preflight SKIPPED by PYFORGE_PREFLIGHT_SKIP=1 -- journaled in .steward/preflight-skips.log" >&2
  exit 0
fi

# git exports its own locator variables to a hook (GIT_DIR, GIT_WORK_TREE, GIT_INDEX_FILE,
# GIT_PREFIX; GIT_DIR points at .git/worktrees/<name> from a worktree). Any suite that
# `git init`s a temp repository would "re-init" that path instead and every `git add` there
# would hit the wrong repository -- the CFE regression suite did exactly that on the hook's
# first live run (2026-09-20). pr-preflight runs on the checked-out tree, never on git's env.
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_PREFIX GIT_COMMON_DIR GIT_OBJECT_DIRECTORY

# Story 241.4: PYFORGE_PREFLIGHT=off|touched|full, touched by default, behind
# pyforge.steward.gate.pre_push. The helper lives in the checkout that holds this
# script, so a test that invokes the real hook still reads the worktree's code.
_hook_checkout() {
  local src dir
  src="${BASH_SOURCE[0]}"
  dir="$(cd "$(dirname "$src")" && pwd)"
  if [ -d "$dir/../src/shared/packages/pyforge-steward/src/pyforge/steward" ]; then
    (cd "$dir/.." && pwd)
    return 0
  fi
  printf '%s\n' "$repo_root"
}

_gate_python() {
  local checkout="$1" common primary py
  for py in \
    "$checkout/.pixi/envs/pyforge-guild/bin/python" \
    "$checkout/.pixi/envs/pyforge-steward/bin/python"
  do
    if [ -x "$py" ]; then
      printf '%s\n' "$py"
      return 0
    fi
  done
  common="$(git -C "$checkout" rev-parse --path-format=absolute --git-common-dir 2>/dev/null || true)"
  if [ -n "$common" ]; then
    primary="$(dirname "$common")"
    for py in \
      "$primary/.pixi/envs/pyforge-guild/bin/python" \
      "$primary/.pixi/envs/pyforge-steward/bin/python"
    do
      if [ -x "$py" ]; then
        printf '%s\n' "$py"
        return 0
      fi
    done
  fi
  command -v python3
}

_run_pre_push_gate() {
  local checkout py
  checkout="$(_hook_checkout)"
  py="$(_gate_python "$checkout")"
  PYTHONPATH="$checkout/src/shared/packages/pyforge-steward/src:$checkout/src/shared/packages/pyforge-core/src${PYTHONPATH:+:$PYTHONPATH}" \
    "$py" -m pyforge.steward.pre_push_gate
}

gate_line=""
if gate_line="$(_run_pre_push_gate)"; then
  gate_action="${gate_line%%$'\t'*}"
  gate_rest="${gate_line#*$'\t'}"
  gate_scope="${gate_rest%%$'\t'*}"
  gate_rest="${gate_rest#*$'\t'}"
  gate_reason="${gate_rest%%$'\t'*}"
  gate_message="${gate_rest#*$'\t'}"
else
  gate_status=$?
  if [ "$gate_status" -eq 2 ]; then
    echo "[pre-push] ${gate_line:-PYFORGE_PREFLIGHT is not off, touched or full} -- push refused. Use off, touched or full." >&2
    exit 1
  fi
  gate_action="legacy"
  gate_scope=""
  gate_reason=""
  gate_message="helper unavailable"
fi

if [ "$gate_action" = "refuse" ]; then
  echo "[pre-push] ${gate_message} -- push refused. Use off, touched or full." >&2
  exit 1
fi

if [ "$gate_action" = "skip" ]; then
  journal_skip "${gate_reason:-${PYFORGE_PREFLIGHT_SKIP_REASON:-no reason given}}"
  echo "[pre-push] pr-preflight SKIPPED by ${gate_message} -- journaled in .steward/preflight-skips.log" >&2
  exit 0
fi

# What a push runs. Gate on (Story 241.4): PYFORGE_PREFLIGHT chooses touched or full.
# Gate off: the full scope, unless the pusher set PYFORGE_PREFLIGHT_SCOPE (Story 165.11).
# A scope below `full` is journaled like a skip, never silent.
# The hook neither sets nor drops PYFORGE_PREFLIGHT_BASE: a base the pusher
# sets is pr-preflight's to read, and it refuses one it cannot resolve (exit 2), never falling back to main.
if [ "$gate_action" = "run" ]; then
  export PYFORGE_PREFLIGHT_SCOPE="$gate_scope"
elif [ -z "${PYFORGE_PREFLIGHT_SCOPE:-}" ]; then
  export PYFORGE_PREFLIGHT_SCOPE=full
elif [ "$PYFORGE_PREFLIGHT_SCOPE" != "full" ]; then
  journal_skip "PYFORGE_PREFLIGHT_SCOPE=$PYFORGE_PREFLIGHT_SCOPE kept by the pusher below the full scope"
  echo "[pre-push] PYFORGE_PREFLIGHT_SCOPE=$PYFORGE_PREFLIGHT_SCOPE is below the full scope -- kept (journaled in .steward/preflight-skips.log)" >&2
fi

echo "[pre-push] running pr-preflight ($PYFORGE_PREFLIGHT_SCOPE scope) for $branch@$head_sha (PYFORGE_PREFLIGHT=off or PYFORGE_PREFLIGHT_SKIP=1 to opt out, journaled)" >&2
if ! pixi run --frozen -e pyforge-guild pr-preflight; then
  echo "[pre-push] pr-preflight is red -- push refused. Fix locally, or PYFORGE_PREFLIGHT=off with PYFORGE_PREFLIGHT_SKIP_REASON set." >&2
  exit 1
fi

# Story 117.5 (CAP-175): per-lane budget report from the journal — warn only, never blocks the push (D3).
pixi run --frozen -e pyforge-guild preflight-budget || true

# Story 46.2 (SCRIBE-CAP-40, operator ruling 2026-12-19 (em)): how long private rules wait for promotion into team memory —
# local, advisory, never blocks the push; its exit code, whatever it is, never reaches this script's. A `pixi run` can hang
# while another worktree solves, so the call is cut off after PYFORGE_PROMOTION_LAG_TIMEOUT seconds (default 60) where
# `timeout` exists.
if command -v timeout >/dev/null 2>&1; then
  timeout "${PYFORGE_PROMOTION_LAG_TIMEOUT:-60}" pixi run --frozen -e pyforge-guild scribe-promotion-lag || true
else
  pixi run --frozen -e pyforge-guild scribe-promotion-lag || true
fi
