# AGENTS.md

Godot Engine 4.8. This `cmake` branch is a fork adding a parallel CMake build;
SCons remains the reference build. `cmake/README.md` documents CMake status and
options. The `upstream` remote is `godotengine/godot`.

## Build

AI agents must load the `godot-cmake-build` skill (`@godot-cmake-build`) before compiling the workspace, and follow its commands. Use CMake for all builds; do not use SCons or another build system unless the user explicitly requests it or CMake does not support the target.

```sh
# CMake (preferred)
cmake --preset linux-editor
cmake/build.sh linux-editor

# SCons (reference only)
scons platform=linuxbsd target=editor dev_build=yes
```

- Both write `bin/godot.<platform>.<target>.<arch>` plus option suffixes (`.dev`, `.double`, `.san`, ...); builds overwrite each other.
- CMake options mirror SCons (`platform`, `target`, `dev_build`, `tests`, `scu_build`, ...). Presets: `linux-editor`, `linux-editor-dev`, `linux-editor-clang`.
- `linux-editor-dev` does not enable tests. Add `-Dtests=ON` (or `-Ddev_mode=ON`) for a test-capable binary.
- Linux CMake requirements: Ninja, Python >= 3.10, and `wayland-scanner` (`libwayland-bin`).
- Always build through `cmake/build.sh` (one job less than the CPU count, memory-gated, swap disabled on Linux). Do not pass `--parallel` to `cmake --build` directly.
- CMake supports LinuxBSD, Windows/MinGW, Web (Emscripten 6.x), Android (NDK 29), and macOS arm64. It does not support MSVC, iOS, visionOS, custom modules, or `builtin_*=OFF`; web/Android template packaging is incomplete. Do not assume SCons parity.

## Tests

```sh
cmake --preset linux-editor -Dtests=ON
cmake/build.sh linux-editor
./bin/godot.linuxbsd.editor.x86_64 --headless --test --force-colors
./bin/godot.linuxbsd.editor.x86_64 --headless --test --test-case="*<name>*"
```

- Run from the repository root; tests require `tests/data` relative to the cwd.
- `tests/CMakeLists.txt` and `tests/SCsub` auto-discover test files. Scaffold one with `python tests/create_test.py <PascalCaseName> <subdir>`. SCons equivalent: build with `tests=yes`.

## Keep SCons and CMake in sync

- Each component `CMakeLists.txt` is a checked-in translation of its `SCsub`, not regenerated. Update it when source lists, per-file defines/includes, or platform conditions change.
- CMake source lists are flat per component (all `core/` sources are in `core/CMakeLists.txt`) and duplicate platform files in `if(platform STREQUAL ...)` blocks.
- New modules need `modules/<name>/CMakeLists.txt` plus an entry in `GODOT_ALL_MODULES` (`cmake/GodotModules.cmake`), kept in sync with `modules/*/config.py`.
- `cmake/GenerateFiles.py` reuses the SCons `*_builders.py` at configure time. `*.gen.*` files next to sources are gitignored; never edit or commit them.

## Conventions

- Format before committing: `.pre-commit-config.yaml` runs pinned clang-format, ruff, codespell, copyright/header checks, include validation, and doc checks. CI uses `prek`.
- C++ uses tabs; Python uses 4-space indentation. Use the repo `.clang-format`, not a system formatter.
- Scripting API changes must update `doc/classes/*.xml` (or `modules/<name>/doc_classes`); the `make-rst` and `doc-status` hooks fail otherwise.
- This branch's commits use `CMake: <description>` titles with milestone tags such as `(M4)`.
