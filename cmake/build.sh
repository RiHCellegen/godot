#!/usr/bin/env bash
# Build Godot with CMake using one job less than the CPU count.
# cmake/memgate.sh holds compiles back while physical RAM is short, and the
# build runs with swap disabled when a systemd user scope is available.
set -euo pipefail

if (($# < 1)); then
	echo "usage: cmake/build.sh <preset|build-dir> [cmake --build args...]" >&2
	exit 2
fi

target=$1
shift
if [[ -d $target ]]; then
	build=(--build "$target")
else
	build=(--build --preset "$target")
fi

cores=$(getconf _NPROCESSORS_ONLN 2>/dev/null || echo 1)
jobs=$((cores > 1 ? cores - 1 : 1))

state=$(mktemp -d "${TMPDIR:-/tmp}/godot-cmake-gate.XXXXXX")
trap 'rm -rf "$state"' EXIT
export GODOT_BUILD_STATE=$state

if [[ -r /proc/meminfo ]]; then
	echo "Building with $jobs job(s), throttled to fit in physical RAM."
else
	echo "Building with $jobs job(s)."
fi
if systemd-run --user --scope -q -p MemorySwapMax=0 true 2>/dev/null; then
	export GODOT_BUILD_SCOPED=1
	systemd-run --user --scope -q -p MemorySwapMax=0 -- \
		cmake "${build[@]}" -j "$jobs" "$@"
else
	if [[ -r /proc/meminfo ]]; then
		echo "warning: systemd user scope unavailable; swap is not disabled" >&2
	fi
	cmake "${build[@]}" -j "$jobs" "$@"
fi
