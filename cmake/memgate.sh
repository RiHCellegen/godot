#!/usr/bin/env bash
# Compile gate: admit a new compile only while physical RAM has room for it.
# Used as RULE_LAUNCH_COMPILE; inert unless cmake/build.sh exports the state dir.
set -u

if [ -z "${GODOT_BUILD_STATE:-}" ] || [ ! -r /proc/meminfo ]; then
	exec "$@"
fi
command -v flock >/dev/null 2>&1 || exec "$@"

state=$GODOT_BUILD_STATE
[ -d "$state" ] && [ -w "$state" ] || exec "$@"

# Measured on this tree: the build averages ~0.2 GiB per running compile and
# the heaviest normal TU peaks at ~0.8 GiB, so reserve 512 MiB per compile.
# doc_translations.gen.cpp (124 MB of source) peaks at 4 GiB, so reserve
# 4.5 GiB for it. Another 512 MiB stays free for CMake/Ninja.
reserve_kb=$((512 * 1024))
case "$*" in
*editor/translations/doc_translations.gen.cpp*) reserve_kb=$((4608 * 1024)) ;;
esac
floor_kb=$((512 * 1024))

exec 9>"$state/lock"
shopt -s nullglob

while :; do
	flock 9

	# Drop reservations left by compiles that were killed instead of exiting.
	committed_kb=0
	active=0
	for token in "$state"/job.*; do
		pid=${token##*/job.}
		pid=${pid%%.*}
		if kill -0 "$pid" 2>/dev/null; then
			held=$(cat "$token" 2>/dev/null)
			case $held in
			'' | *[!0-9]*) held=0 ;;
			esac
			((active++))
			committed_kb=$((committed_kb + held))
		else
			rm -f "$token"
		fi
	done

	avail_kb=0
	while read -r key value _; do
		if [ "$key" = "MemAvailable:" ]; then
			avail_kb=$value
			break
		fi
	done < /proc/meminfo

	# MemAvailable already excludes the build's own anon pages; add them back
	# so the budget does not shrink as the running compiles use it.
	budget_kb=$avail_kb
	if [ "${GODOT_BUILD_SCOPED:-}" = 1 ]; then
		stat=/sys/fs/cgroup$(sed -n 's/^0:://p' /proc/self/cgroup)/memory.stat
		if [ -r "$stat" ]; then
			anon_kb=0
			read -r anon_kb < <(awk '/^anon /{print int($2 / 1024)}' "$stat")
			budget_kb=$((budget_kb + anon_kb))
		fi
	fi

	# Always admit one job so a machine full of other apps cannot stall the
	# build; otherwise the reservations must fit the live budget.
	if ((active == 0 || committed_kb + reserve_kb <= budget_kb - floor_kb)); then
		token=$state/job.$$.$RANDOM
		echo "$reserve_kb" >"$token"
		flock -u 9
		break
	fi

	flock -u 9
	sleep 0.2
done

trap 'rm -f "$token"; exit 130' INT
trap 'rm -f "$token"; exit 143' TERM
"$@"
status=$?
rm -f "$token"
exit "$status"
