---
name: Godot CMake Build
description: Build this Godot fork with CMake on LinuxBSD for editor or export template, in debug or release mode. Use when asked to compile, rebuild, or verify a Godot build with CMake.
---

# Godot CMake Build

Run from the repository root. Requires CMake >= 3.24, Ninja, Python >= 3.10,
and `wayland-scanner` (`libwayland-bin`).

`CMAKE_BUILD_TYPE` is not used. The Godot `target`, `dev_build`, and
`debug_symbols` options select optimization and debug features instead.
`editor` and `template_debug` compile with debug features; `template_release`
does not. Use one build directory per configuration.

## Editor, release

```sh
cmake --preset linux-editor
cmake/build.sh linux-editor
```

Output: `bin/godot.linuxbsd.editor.x86_64`

## Editor, debug

Developer build: dev-only code plus debug symbols, `-O0`.

```sh
cmake --preset linux-editor-dev
cmake/build.sh linux-editor-dev
```

Output: `bin/godot.linuxbsd.editor.dev.x86_64`

## Template, debug

```sh
cmake -S . -B build/linux-template-debug -G Ninja \
  -Dplatform=linuxbsd -Dtarget=template_debug
cmake/build.sh build/linux-template-debug
```

Output: `bin/godot.linuxbsd.template_debug.x86_64`

## Template, release

```sh
cmake -S . -B build/linux-template-release -G Ninja \
  -Dplatform=linuxbsd -Dtarget=template_release
cmake/build.sh build/linux-template-release
```

Output: `bin/godot.linuxbsd.template_release.x86_64`

## Verify

```sh
./bin/godot.linuxbsd.editor.x86_64 --version
./bin/godot.linuxbsd.editor.dev.x86_64 --version
./bin/godot.linuxbsd.template_debug.x86_64 --version
./bin/godot.linuxbsd.template_release.x86_64 --version
```

## Notes

- Always run the configuration command before building, even if the build
  directory already exists: generated files are written into the source tree
  and their content depends on the target. Never build two configurations at
  the same time.
- `cmake/build.sh` uses one job less than the CPU count and throttles compiles to stay in RAM. Pass `-j N` (e.g. `cmake/build.sh linux-editor -j 2`) if the link step runs out of memory. Do not call `cmake --build ... --parallel` directly, or the gate and swap cap are skipped.
- The `linux-editor` and `linux-editor-clang` presets use `scu_build=ON` for faster clean builds; `linux-editor-dev` and raw template builds stay per-file. Add `-Dscu_build=OFF` to a release configure if you need per-file incremental rebuilds.
- Builds write into `build/` and `bin/`; both are git-ignored.
