# Godot CMake build

This is a parallel CMake build for Godot. SCons remains unchanged and is still
the reference build.

## Status

Implemented for **LinuxBSD**: editor, `template_debug`, `template_release`,
tests, `library_type` (static/shared), SCU, double precision, sanitizers, LTO,
feature build profiles, separate debug symbols, and ccache/compiledb. All
default modules and bundled thirdparty are built.

Implemented for **Windows** with MinGW-w64: editor and export templates,
cross-compiling from Linux (`x86_64-w64-mingw32-*` is selected automatically)
or building natively. Source lists are shared with the LinuxBSD build and
select platform files with `if(platform STREQUAL ...)`.

Implemented for **Web** with Emscripten 6.x: editor, `template_debug`, and
`template_release`. `EMSDK` or `emcc` in `PATH` selects the toolchain
automatically. The build produces `.js` and `.wasm`; web template zips and the
engine JS wrapper are not generated yet.

Implemented for **Android** with NDK 29: editor and export templates for
arm64/arm32, producing `libgodot.android.<target>.<arch>.so`. APK/AAB packaging
through Gradle is not wired into CMake yet.

Implemented for **macOS** (arm64, Metal): editor and export templates on a
Darwin host, with a macOS CMake job in the macOS workflow.

Not implemented yet: MSVC (and therefore the Windows CI runner), iOS, visionOS,
web/Android template packaging, custom modules, and system-library variants
(`builtin_*=OFF`). Those are tracked as follow-up milestones.

## Configure and build

```sh
cmake --preset linux-editor
cmake/build.sh linux-editor
./bin/godot.linuxbsd.editor.x86_64 --version
```

Without presets:

```sh
cmake -S . -B build/linux-editor -G Ninja -Dplatform=linuxbsd -Dtarget=editor
cmake/build.sh build/linux-editor
```

`CMakePresets.json` also contains `linux-editor-dev` and `linux-editor-clang`.
Generator and output naming follow SCons: `bin/godot.<platform>.<target>.<arch>`.

The `linux-editor` and `linux-editor-clang` presets enable `scu_build`, which
merges up to 8 sources per compilation unit and cuts a clean build by about
20% on the same machine. `linux-editor-dev` keeps `scu_build=OFF` so touching
one file only recompiles that file. Export templates default to per-file units;
add `-Dscu_build=ON` for faster clean template builds.

## Parallelism and memory

`cmake/build.sh` builds with one job less than the CPU count. On Linux it also:

- runs the build in `systemd-run --user --scope` with `MemorySwapMax=0`, so the
  build cannot allocate onto swap. When no systemd user manager is available
  it prints a warning and builds without the swap cap.
- puts `cmake/memgate.sh` in front of every compile (CMake
  `RULE_LAUNCH_COMPILE`). The gate reserves 512 MiB per compile (4.5 GiB for the
  large generated translation unit) plus a 512 MiB floor, against
  `MemAvailable` plus the build's own cgroup usage, so concurrency drops when
  RAM is short and climbs back when it frees. It wraps
  `c_compiler_launcher`/`cpp_compiler_launcher`, so ccache/sccache still work.

Extra arguments pass through to `cmake --build`, so
`cmake/build.sh linux-editor -j 2` overrides the job count. Plain
`cmake --build` runs no gate and applies no memory limit.

## Options

Option names mirror SCons, so existing commands translate directly:

```sh
-Dplatform=linuxbsd -Dtarget=editor -Darch=x86_64
-Ddev_build=ON -Dtarget=template_release -Dmodule_mono_enabled=ON
```

`CC`, `CXX`, `LINK`, and `AR` select the toolchain, and `c_compiler_launcher` /
`cpp_compiler_launcher` select ccache/sccache.

SCons-only options are accepted for compatibility but map to CMake facilities:

| SCons option | CMake equivalent |
| --- | --- |
| `ninja=yes` | `-G Ninja` |
| `compiledb=yes` | `-Dcompiledb=ON` (sets `CMAKE_EXPORT_COMPILE_COMMANDS`) |
| `num_jobs=N` | `cmake/build.sh ... -j N` |
| `verbose=yes` | `-Dverbose=ON` (`CMAKE_VERBOSE_MAKEFILE`) |
| `cache_path=...` | `-Dc_compiler_launcher=ccache` / `sccache` |
| `vsproj=yes` | Visual Studio generator |
| `progress=yes` | no equivalent (generator output) |
| `redirect_build_objects=yes` | CMake already builds out of tree |

`profile=<file>.py` (`custom.py`) is not parsed. Use a CMake initial-cache file
(`cmake -C profile.cmake`) or `build_profile=<file>.json`.

## Layout

- `CMakeLists.txt` — top-level options, code generation, component order.
- `cmake/GodotOptions.cmake` — cache options mirroring `SConstruct`.
- `cmake/GodotCompiler.cmake` — optimization, warnings, sanitizers, LTO.
- `cmake/GodotPlatform.cmake` — platform/arch detection and platform defines.
- `cmake/GodotHelpers.cmake` — static-library and module helpers.
- `cmake/GenerateFiles.py` — invokes the existing `*_builders.py` generators.
- `cmake/WaylandProtocols.py` — `wayland-scanner` protocol generation.
- Per-directory `CMakeLists.txt` files — source lists translated from `SCsub`.

Generated files are written next to their sources, matching the SCons build, and
are covered by the existing `*.gen.*` ignore rule.

## Adding platforms

The next milestones add Windows, macOS, Android, iOS/visionOS, and Web. Keep the
same option names and extend `cmake/GodotPlatform.cmake` plus each platform's
`CMakeLists.txt`.
