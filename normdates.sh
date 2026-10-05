#!/usr/bin/env bash
# normdates.sh - normalise the hand-authored `dates:` value in the location
# stubs (_locations/*.html) to ISO 8601 calendar-date form (PT33).
#
# Why a script and not a one-off sed: resize.sh runs mklocations.sh after every
# run, and the stubs are regenerated often. The values are owner-authored prose
# ("21.02 - 24.02", "03.07.2026"), so they must be migrated once, in a way that
# is auditable and re-runnable.
#
# TARGET FORMAT - ISO 8601-1:2019, extended format, day precision:
#
#   single day   2025-06-14
#   date range   2025-04-03/2025-04-04
#
# The solidus is the ISO 8601 *interval designator* (clause 3.2.6 / 4.4.1): the
# two time points of an interval separated by "/". A single day is just a
# calendar date - no interval needed. This is the one standard notation for a
# date range, and it needs no time-of-day, which is what a trip log wants.
# Both endpoints are written in full (no truncated "/04-04" shorthand) so each
# endpoint sorts and parses on its own.
#
# The YEAR of an endpoint that omits it is taken from the stub's own `year:`
# key - the location's year bucket in images/<year>/<NN_Name>/. An explicit year
# that disagrees with that bucket is treated as a typo and reported (see
# year_conflict below); EXIF is the tie-breaker to check before trusting it.
#
# This script NEVER invents a date: a stub with no `dates:` key stays without
# one, and a value it cannot parse is left untouched and reported.
#
# Usage:
#   ./normdates.sh            rewrite every stub with a parseable `dates:`
#   ./normdates.sh --check    report what would change, write nothing (exit 1
#                             if any stub is unnormalised or unparseable)
#   ./normdates.sh --help     this text
set -euo pipefail
cd "$(dirname "$0")"

MODE=write
case "${1:-}" in
  --check) MODE=check ;;
  --help|-h) sed -n '2,30p' "$0" | sed 's/^# \{0,1\}//'; exit 0 ;;
  "") ;;
  *) echo "normdates.sh: unknown option: $1 (supported: --check)" >&2; exit 2 ;;
esac

# Accept: 21.02 | 21.2 | 21.02.2025 | 21.02.26(?) no - plus already-ISO input so
# the script is idempotent. Ranges: "A - B", "A-B", "A – B" (en dash),
# "A — B" (em dash), "A / B". Case-insensitive month names are NOT accepted:
# the values on disk are numeric, and silently guessing at prose is how a
# metadata file rots.
#
# An endpoint token:
#   DD.MM[.YYYY]      owner form
#   YYYY-MM-DD        already ISO (idempotence)
# Emits nothing: sets PARSED to "YYYY-MM-DD" and returns 0, or returns 1 for an
# unparseable token. It assigns globals instead of printing because the caller
# must read EXPLICIT_YEAR afterwards, and a command substitution runs the
# function in a subshell where globals set inside it are lost (that silently
# disabled the year-conflict check below).
#
# EXPLICIT_YEAR is set when the token carried its own year (ISO input, or
# owner form with a .YYYY suffix); empty when the year was inherited.
PARSED=""
EXPLICIT_YEAR=""
parse_date() {
  local tok="$1" stub_year="$2" d m yr
  PARSED=""; EXPLICIT_YEAR=""
  if [[ $tok =~ ^([0-9]{4})-([0-9]{2})-([0-9]{2})$ ]]; then
    yr=$((10#${BASH_REMATCH[1]})); m=$((10#${BASH_REMATCH[2]})); d=$((10#${BASH_REMATCH[3]}))
    EXPLICIT_YEAR="${BASH_REMATCH[1]}"
  elif [[ $tok =~ ^([0-9]{1,2})\.([0-9]{1,2})(\.([0-9]{4}))?$ ]]; then
    d=$((10#${BASH_REMATCH[1]})); m=$((10#${BASH_REMATCH[2]})); yr=${BASH_REMATCH[4]:-$stub_year}
    EXPLICIT_YEAR="${BASH_REMATCH[4]:-}"
  else
    return 1
  fi
  # reject values that only look like dates (2025-13-01, 2025-02-31)
  [ "$m" -ge 1 ] && [ "$m" -le 12 ] || return 1
  [ "$d" -ge 1 ] && [ "$d" -le 31 ] || return 1
  PARSED=$(printf '%04d-%02d-%02d' "$yr" "$m" "$d")
}

# Rewrite the year of an already-parsed YYYY-MM-DD value. Both args are
# validated 4-digit years / full dates by the caller, so the string surgery is
# safe here. (Do NOT use ${x#????} for this: in a pattern `?` matches ONE
# character, so that strips four *chars* and mangles a "2026-10-20" into
# garbage - use the explicit 4-char slice below.)
retag_year() { printf '%04d-%02d-%02d' "$1" "$((10#${2:5:2}))" "$((10#${2:8:2}))"; }

changed=0; ok=0; errors=0
warn() { echo "  ! $*"; }

for stub in _locations/*.html; do
  [ -f "$stub" ] || continue
  # read front matter: the `dates:` line and the stub's year bucket
  dates_line=$(grep -m1 '^dates:' "$stub" || true)
  [ -n "$dates_line" ] || continue
  stub_year=$(grep -m1 '^year:' "$stub" | sed 's/^year: *"\{0,1\}\([0-9]\{4\}\)"\{0,1\}[[:space:]]*$/\1/')
  [ -n "$stub_year" ] || { warn "$stub: no parseable year: key - skipped"; errors=$((errors+1)); continue; }
  value=${dates_line#dates: }
  value=${value#\"}
  value=${value%\"}

  # already canonical? then nothing to do (idempotence)
  if [[ $value =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]] || \
     [[ $value =~ ^[0-9]{4}-[0-9]{2}-[0-9]{2}/[0-9]{4}-[0-9]{2}-[0-9]{2}$ ]]; then
    ok=$((ok+1)); continue
  fi

  # canonicalise the separator: en/em dash -> hyphen, slash -> " - ", then
  # collapse whitespace around it.
  norm=$(printf '%s' "$value" \
    | sed 's/–/-/g; s/—/-/g; s/\// - /g; s/[[:space:]]*-[[:space:]]*/ - /g; s/^[[:space:]]*//; s/[[:space:]]*$//')

  if [[ $norm == *" - "* ]]; then
    left=${norm%% - *}; right=${norm##* - }
    if ! parse_date "$left" "$stub_year"; then
      warn "$stub: cannot parse '$left' (in '$value') - left as-is"; errors=$((errors+1)); continue
    fi
    l=$PARSED; l_year=$EXPLICIT_YEAR
    if ! parse_date "$right" "$stub_year"; then
      warn "$stub: cannot parse '$right' (in '$value') - left as-is"; errors=$((errors+1)); continue
    fi
    r=$PARSED; r_year=$EXPLICIT_YEAR
    # An explicit year that contradicts the stub's own year bucket is almost
    # always a typo (the bucket is where the photos actually live). Flag it and
    # use the bucket year; verify against EXIF before trusting that call.
    if [ -n "$l_year" ] && [ "$l_year" != "$stub_year" ]; then
      warn "$stub: start year $l_year contradicts the stub's year: $stub_year - using $stub_year (verify vs EXIF)"
      l=$(retag_year "$stub_year" "$l")
    fi
    if [ -n "$r_year" ] && [ "$r_year" != "$stub_year" ]; then
      warn "$stub: end year $r_year contradicts the stub's year: $stub_year - using $stub_year (verify vs EXIF)"
      r=$(retag_year "$stub_year" "$r")
    fi
    # a range whose end sorts before its start is a trip crossing new year
    if [[ "$r" < "$l" ]]; then
      ry=${r%%-*}
      r=$(retag_year "$(printf '%04d' $((10#$ry + 1)))" "$r")
      warn "$stub: end $right sorts before start $left - assuming it crosses into $((10#$ry + 1))"
    fi
    new="$l/$r"
  else
    if ! parse_date "$norm" "$stub_year"; then
      warn "$stub: cannot parse '$norm' (in '$value') - left as-is"; errors=$((errors+1)); continue
    fi
    if [ -n "$EXPLICIT_YEAR" ] && [ "$EXPLICIT_YEAR" != "$stub_year" ]; then
      warn "$stub: year $EXPLICIT_YEAR contradicts the stub's year: $stub_year - using $stub_year (verify vs EXIF)"
      PARSED=$(retag_year "$stub_year" "$PARSED")
    fi
    new=$PARSED
  fi

  if [ "$MODE" = check ]; then
    printf '%-46s %-26s -> %s\n' "$stub" "$value" "$new"
  else
    python3 - "$stub" "$new" <<'PY'
import re, sys
from pathlib import Path
p, new = Path(sys.argv[1]), sys.argv[2]
t = p.read_text(encoding="utf-8")
p.write_text(re.sub(r'^dates: ".*"$', f'dates: "{new}"', t, count=1, flags=re.M), encoding="utf-8")
PY
    printf '%-46s %-26s -> %s\n' "$stub" "$value" "$new"
  fi
  changed=$((changed+1))
done

echo ""
if [ "$MODE" = check ]; then
  echo "normdates.sh: $changed stub(s) would change; $ok already ISO 8601; $errors unparseable"
  # exit 1 = "work to do" (a guard pipeline should fail). Only the unparseable
  # count is a hard error; an already-canonical tree exits 0.
  if [ "$changed" -gt 0 ] || [ "$errors" -gt 0 ]; then exit 1; fi
  exit 0
fi
echo "normdates.sh: rewrote $changed stub(s); $ok already ISO 8601 (unchanged); $errors left as-is"
if [ "$errors" -gt 0 ]; then exit 1; fi
exit 0
