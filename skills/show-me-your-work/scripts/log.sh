#!/usr/bin/env bash
# Append one row to a show-me-your-work decision log (TSV), creating the log if needed.
# Usage: log.sh <logfile> <run> <phase> <decision> <why> <evidence> <result>
#   run       this conversation's id; a pickup or replacement agent uses its own
#   phase     the phase or workstream
#   decision  what was chosen or done, one line
#   why       the reason in plain words
#   evidence  a pointer: commit, pull request, file:line or artifact path; "none" if there is none
#   result    the outcome: tests green, reverted, INCONCLUSIVE, open
set -euo pipefail

header=$'ts\trun\tphase\tdecision\twhy\tevidence\tresult'
fail() { printf 'log.sh: %s\n' "$1" >&2; exit 1; }

if [ "$#" -ne 7 ]; then
	sed -n '3,9s/^# \{0,1\}//p' "$0" >&2
	exit 1
fi

logfile="$1"
shift

names=(run phase decision why evidence result)
row="$(date -u +%Y-%m-%dT%H:%M:%SZ)"
for name in "${names[@]}"; do
	value="$(printf '%s' "$1" | tr '\t\n\r' '   ')"
	shift
	[ -n "${value//[[:space:]]/}" ] || fail "$name is empty; write it, or 'none' for missing evidence"
	# A spreadsheet runs a cell that starts with one of these, and cells can hold text others wrote.
	case "$value" in
		[=+@-]*) value="'$value" ;;
	esac
	row+=$'\t'"$value"
done

mkdir -p -- "$(dirname -- "$logfile")"
# Use `>>` here, never `>`. A network mount can fail this test for a log
# that exists. Then the cost is one stray header line, not the rows.
if [ ! -s "$logfile" ]; then
	printf '%s\n' "$header" >> "$logfile"
fi
IFS= read -r first < "$logfile" || true
[ "$first" = "$header" ] || fail "$logfile has other columns; start a new log beside it"
[ -z "$(tail -c 1 -- "$logfile")" ] || printf '\n' >> "$logfile"
printf '%s\n' "$row" >> "$logfile"
