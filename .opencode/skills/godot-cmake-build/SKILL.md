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
cmake --build --preset linux-editor --parallel
```

Output: `bin/godot.linuxbsd.editor.x86_64`

## Editor, debug

Developer build: dev-only code plus debug symbols, `-O0`.

```sh
cmake --preset linux-editor-dev
cmake --build --preset linux-editor-dev --parallel
```

Output: `bin/godot.linuxbsd.editor.dev.x86_64`

## Template, debug

```sh
cmake -S . -B build/linux-template-debug -G Ninja \
  -Dplatform=linuxbsd -Dtarget=template_debug
cmake --build build/linux-template-debug --parallel
```

Output: `bin/godot.linuxbsd.template_debug.x86_64`

## Template, release

```sh
cmake -S . -B build/linux-template-release -G Ninja \
  -Dplatform=linuxbsd -Dtarget=template_release
cmake --build build/linux-template-release --parallel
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
- Lower `--parallel N` if the link step runs out of memory.
- Builds write into `build/` and `bin/`; both are git-ignored.
- Core count used in verification: `--parallel 8` on 8 cores / 11 GB RAM.
