#!/usr/bin/env python3
"""Generate Godot's checked-in-source generated files for a CMake build.

The existing generator functions are reused (they are plain Python), with a
small Node/Env shim in cmake/Builders.py. This keeps generation logic in one
place instead of duplicating it in CMake.

Run at CMake configure time. Generated files live next to their sources, just
like the SCons build, and are covered by the existing *.gen.* gitignore rule.
"""

from __future__ import annotations

import glob
import importlib.util
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
sys.path.insert(0, str(ROOT / "cmake"))

import methods  # noqa: E402
from Builders import Env, Node, ValueNode  # noqa: E402


def load_module(name: str, relative_path: str):
    path = ROOT / relative_path
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


def read_config(path: Path) -> dict:
    config = {}
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip().lstrip(";").strip()
        if not line or line.startswith("#"):
            continue
        key, _, value = line.partition("=")
        config.setdefault(key, []).append(value)
    return config


def cfg(config: dict, key: str, default: str = "") -> str:
    values = config.get(key)
    return values[0] if values else default


def cfg_bool(config: dict, key: str, default: bool = False) -> bool:
    value = cfg(config, key, "1" if default else "0").lower()
    return value in ("1", "true", "yes", "on")


def cfg_list(config: dict, key: str) -> list[str]:
    return list(config.get(key, []))


def ensure_parent(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)


def generate(config: dict) -> None:
    platform = cfg(config, "platform", "linuxbsd")
    target = cfg(config, "target", "editor")
    editor_build = cfg_bool(config, "editor_build", target == "editor")
    no_editor_splash = cfg_bool(config, "no_editor_splash", True)
    production = cfg_bool(config, "production", False)
    dev_build = cfg_bool(config, "dev_build", False)
    builtin_certs = cfg_bool(config, "builtin_certs", True)
    system_certs_path = cfg(config, "system_certs_path", "")
    enabled_modules = set(cfg_list(config, "module"))
    all_modules = cfg_list(config, "all_module")
    if not all_modules:
        all_modules = sorted(p.name for p in (ROOT / "modules").iterdir() if p.is_dir())

    env = Env(
        {
            "platform": platform,
            "target": target,
            "editor_build": editor_build,
            "dev_build": dev_build,
            "production": production,
            "profiler": cfg(config, "profiler", "none"),
            "profiler_sample_callstack": cfg_bool(config, "profiler_sample_callstack"),
            "profiler_track_memory": cfg_bool(config, "profiler_track_memory"),
            "profiler_record_on_demand": cfg_bool(config, "profiler_record_on_demand", True),
            "module_mono_enabled": "mono" in enabled_modules,
            "precision": cfg(config, "precision", "single"),
        }
    )

    core_builders = load_module("core_builders", "core/core_builders.py")
    input_builders = load_module("input_builders", "core/input/input_builders.py")
    profiling_builders = load_module("profiling_builders", "core/profiling/profiling_builders.py")
    modules_builders = load_module("modules_builders", "modules/modules_builders.py")
    editor_builders = load_module("editor_builders", "editor/editor_builders.py")
    template_builders = load_module("template_builders", "editor/template_builders.py")
    editor_icons_builders = load_module("editor_icons_builders", "editor/icons/editor_icons_builders.py")
    editor_theme_builders = load_module("editor_theme_builders", "editor/themes/editor_theme_builders.py")
    default_theme_builders = load_module("default_theme_builders", "scene/theme/default_theme_builders.py")
    default_theme_icons_builders = load_module(
        "default_theme_icons_builders", "scene/theme/icons/default_theme_icons_builders.py"
    )
    platform_builders = load_module("platform_builders", "platform/platform_builders.py")
    main_builders = load_module("main_builders", "main/main_builders.py")
    gles3_builders = load_module("gles3_builders", "gles3_builders.py")
    glsl_builders = load_module("glsl_builders", "glsl_builders.py")
    text_server_adv_builders = load_module(
        "text_server_adv_builders", "modules/text_server_adv/text_server_adv_builders.py"
    )
    test_builders = load_module("test_builders", "tests/test_builders.py")
    make_ltc_lut = load_module("make_ltc_lut", "servers/rendering/storage/make_ltc_lut.py")
    make_virtuals = load_module("make_virtuals", "core/object/make_virtuals.py")
    make_wrappers = load_module("make_wrappers", "core/extension/make_wrappers.py")
    make_interface_header = load_module("make_interface_header", "core/extension/make_interface_header.py")
    make_interface_dumper = load_module("make_interface_dumper", "core/extension/make_interface_dumper.py")

    generated = 0

    def run(func, target_path: str, sources, show: bool = False):
        nonlocal generated
        target_node = Node(ROOT / target_path)
        ensure_parent(Path(target_node.path))
        func([target_node], sources, env)
        generated += 1
        if show:
            print(f"  generated {target_path}")

    def run_multi(func, target_paths, sources):
        nonlocal generated
        targets = [Node(ROOT / p) for p in target_paths]
        for t in targets:
            ensure_parent(Path(t.path))
        func(targets, sources, env)
        generated += len(targets)

    # ------------------------------------------------------------------ core
    version_info = methods.get_version_info("", silent=True)
    git_info = methods.get_git_info()
    run(core_builders.disabled_class_builder, "core/disabled_classes.gen.h",
        [ValueNode(load_disabled_classes(config))])
    run(core_builders.version_info_builder, "core/version_generated.gen.h", [ValueNode(version_info)])
    run(core_builders.version_hash_builder, "core/version_hash.gen.cpp", [ValueNode(git_info)])
    encryption_key = os.environ.get("SCRIPT_AES256_ENCRYPTION_KEY")
    if encryption_key is None:
        encryption_key = os.environ.get("GODOT_SCRIPT_ENCRYPTION_KEY")
    run(core_builders.encryption_key_builder, "core/script_encryption_key.gen.cpp",
        [ValueNode(encryption_key)])
    run(core_builders.make_certs_header, "core/io/certs_compressed.gen.h", [
        Node(ROOT / "thirdparty/certs/ca-bundle.crt"),
        ValueNode(builtin_certs),
        ValueNode(system_certs_path),
    ])
    run(core_builders.make_authors_header, "core/authors.gen.h", [Node(ROOT / "AUTHORS.md")])
    run(core_builders.make_donors_header, "core/donors.gen.h", [Node(ROOT / "DONORS.md")])
    run(core_builders.make_license_header, "core/license.gen.h", [
        Node(ROOT / "COPYRIGHT.txt"), Node(ROOT / "LICENSE.txt"),
    ])
    run(input_builders.make_default_controller_mappings, "core/input/default_controller_mappings.gen.cpp", [
        Node(ROOT / "core/input/gamecontrollerdb.txt"),
        Node(ROOT / "core/input/godotcontrollerdb.txt"),
    ])
    run(make_virtuals.run, "core/object/gdvirtual.gen.h", [])
    run(make_wrappers.run, "core/extension/ext_wrappers.gen.h", [])
    interface_json = Node(ROOT / "core/extension/gdextension_interface.json")
    run(make_interface_dumper.run, "core/extension/gdextension_interface_dump.gen.h", [interface_json])
    run(make_interface_header.run, "core/extension/gdextension_interface.gen.h", [interface_json])
    run(profiling_builders.profiler_gen_builder, "core/profiling/profiling.gen.h", [])

    # --------------------------------------------------------------- servers
    generate_smaa_textures(run, methods)
    run(make_ltc_lut.run, "servers/rendering/storage/ltc_lut.gen.h", [
        Node(ROOT / "servers/rendering/storage/make_ltc_lut.py"),
        Node(ROOT / "servers/rendering/storage/ltc/ltc_lut1.dds"),
        Node(ROOT / "servers/rendering/storage/ltc/ltc_lut2.dds"),
    ])

    # ----------------------------------------------------------------- scene
    run(default_theme_builders.make_fonts_header, "scene/theme/default_font.gen.h", [
        Node(ROOT / "thirdparty/fonts/OpenSans_SemiBold.woff2"),
    ])
    theme_icons = sorted(glob.glob(str(ROOT / "scene/theme/icons/*.svg")))
    if editor_build:
        theme_icons += sorted(glob.glob(str(ROOT / "scene/theme/icons/debug_icons/*.svg")))
    run(default_theme_icons_builders.make_default_theme_icons_action,
        "scene/theme/default_theme_icons.gen.h", [Node(p) for p in theme_icons])

    # ---------------------------------------------------------------- editor
    platform_exporters = sorted(
        p.name for p in (ROOT / "platform").iterdir() if (p / "export/export.cpp").is_file()
    )
    platform_apis = sorted(p.name for p in (ROOT / "platform").iterdir() if (p / "api/api.cpp").is_file())
    doc_class_path = collect_doc_class_path(platform_exporters, enabled_modules)
    if editor_build:
        run(editor_builders.doc_data_class_path_builder, "editor/doc/doc_data_class_path.gen.h",
            [ValueNode(doc_class_path)])
        run(editor_builders.register_exporters_builder, "editor/export/register_exporters.gen.cpp",
            [ValueNode(platform_exporters)])

        docs = sorted(glob.glob(str(ROOT / "doc/classes/*.xml")))
        for directory in sorted(set(doc_class_path.values())):
            docs += sorted(glob.glob(str(ROOT / directory / "*.xml")))
        run(editor_builders.make_doc_header, "editor/doc/doc_data_compressed.gen.h",
            [Node(p) for p in sorted(set(docs))])

        translation_sets = {
            "editor/translations/editor_translations": ROOT / "editor/translations/editor",
            "editor/translations/property_translations": ROOT / "editor/translations/properties",
            "editor/translations/doc_translations": ROOT / "doc/translations",
            "editor/translations/extractable_translations": ROOT / "editor/translations/extractable",
        }
        for base, source_dir in translation_sets.items():
            sources = sorted(glob.glob(str(source_dir / "*.po")))
            run_multi(editor_builders.make_translations,
                      [f"{base}.gen.h", f"{base}.gen.cpp"], [Node(p) for p in sources])

        editor_icons = sorted(glob.glob(str(ROOT / "editor/icons/*.svg")))
        for module in sorted(enabled_modules):
            icon_dir = ROOT / "modules" / module / "icons"
            if icon_dir.is_dir():
                editor_icons += sorted(glob.glob(str(icon_dir / "*.svg")))
        run(editor_icons_builders.make_editor_icons_action, "editor/themes/editor_icons.gen.h",
            [Node(p) for p in sorted(set(editor_icons))])

        fonts = []
        for ext in ("*.ttf", "*.otf", "*.woff", "*.woff2"):
            fonts += glob.glob(str(ROOT / "thirdparty/fonts" / ext))
        run(editor_theme_builders.make_fonts_header, "editor/themes/builtin_fonts.gen.h",
            [Node(p) for p in sorted(set(fonts))])

    # -------------------------------------------------------------- platform
    for exporter in platform_exporters:
        for icon in ("logo", "run_icon"):
            source = ROOT / "platform" / exporter / "export" / f"{icon}.svg"
            if source.is_file():
                run(platform_builders.export_icon_builder,
                    f"platform/{exporter}/export/{icon}_svg.gen.h", [Node(source)])
    run(platform_builders.register_platform_apis_builder, "platform/register_platform_apis.gen.cpp",
        [ValueNode(platform_apis)])

    # --------------------------------------------------------------- modules
    run(modules_builders.modules_enabled_builder, "modules/modules_enabled.gen.h",
        [ValueNode(sorted(enabled_modules))])
    module_dict = {name: f"modules/{name}" for name in all_modules}
    run(modules_builders.register_module_types_builder, "modules/register_module_types.gen.cpp",
        [ValueNode(module_dict), Node(ROOT / "modules/modules_enabled.gen.h")])
    if editor_build:
        templates = sorted(glob.glob(str(ROOT / "modules/gdscript/editor/script_templates/*/*.gd")))
        run(template_builders.make_templates,
            "modules/gdscript/editor/script_templates/templates.gen.h", [Node(p) for p in templates])
    if "text_server_adv" in enabled_modules and cfg_bool(config, "builtin_icu4c", True):
        run(text_server_adv_builders.make_icu_data, "thirdparty/icu4c/icudata.gen.h",
            [Node(ROOT / "thirdparty/icu4c/icudt_godot.dat")])

    # ------------------------------------------------------------------ main
    run(main_builders.make_splash, "main/splash.gen.h", [Node(ROOT / "main/splash.png")])
    if editor_build and not no_editor_splash and (ROOT / "main/splash_editor.png").is_file():
        run(main_builders.make_splash_editor, "main/splash_editor.gen.h",
            [Node(ROOT / "main/splash_editor.png")])
    run(main_builders.make_app_icon, "main/app_icon.gen.h", [Node(ROOT / "main/app_icon.png")])

    # ----------------------------------------------------------------- tests
    if cfg_bool(config, "tests", False):
        test_sources = sorted(
            p for p in (ROOT / "tests").rglob("*.cpp")
            if p.parent != ROOT / "tests"
            and ".scu" not in p.parts
            and not p.name.endswith(".gen.cpp")
        )
        run(test_builders.force_link_builder, "tests/force_link.gen.h",
            [ValueNode([os.path.relpath(p, ROOT / "tests") for p in test_sources])])
        test_headers = []
        for module in sorted(enabled_modules):
            test_headers.extend(sorted((ROOT / "modules" / module / "tests").glob("*.h")))
        run(modules_builders.modules_tests_builder, "modules/modules_tests.gen.h",
            [Node(p) for p in test_headers])

    # --------------------------------------------------------------- shaders
    generated += generate_shaders(gles3_builders, glsl_builders, env)

    if platform == "linuxbsd" and cfg_bool(config, "wayland", True):
        import WaylandProtocols

        WaylandProtocols.generate(ROOT, cfg_bool(config, "use_sowrap", True))
        generated += len(WaylandProtocols.PROTOCOLS) * 2

    print(f"Generated {generated} files for {platform}/{target}.")


def load_disabled_classes(config: dict) -> list[str]:
    profile = cfg(config, "build_profile", "")
    if not profile:
        return []
    path = Path(profile)
    if not path.is_absolute():
        path = ROOT / path
    if not path.is_file():
        return []
    data = json.loads(path.read_text(encoding="utf-8"))
    return list(data.get("disabled_classes", []))


def collect_doc_class_path(platform_exporters: list[str], enabled_modules: set[str]) -> dict[str, str]:
    result = {}
    for platform in platform_exporters:
        doc_dir = ROOT / "platform" / platform / "doc_classes"
        for xml in sorted(doc_dir.glob("*.xml")):
            result[xml.stem] = f"platform/{platform}/doc_classes"
    for module in sorted(enabled_modules):
        doc_dir = ROOT / "modules" / module / "doc_classes"
        for xml in sorted(doc_dir.glob("*.xml")):
            result[xml.stem] = f"modules/{module}/doc_classes"
    return result


def generate_smaa_textures(run, methods) -> None:
    def areatex(target, source, env):
        buffer = methods.get_buffer(str(source[0]))
        with methods.generated_wrapper(str(target[0])) as file:
            file.write(f"""\
#define AREATEX_WIDTH 160
#define AREATEX_HEIGHT 560
#define AREATEX_PITCH (AREATEX_WIDTH * 2)
#define AREATEX_SIZE (AREATEX_HEIGHT * AREATEX_PITCH)

inline constexpr const unsigned char area_tex_png[] = {{
	{methods.format_buffer(buffer, 1)}
}};
""")

    def searchtex(target, source, env):
        buffer = methods.get_buffer(str(source[0]))
        with methods.generated_wrapper(str(target[0])) as file:
            file.write(f"""\
#define SEARCHTEX_WIDTH 64
#define SEARCHTEX_HEIGHT 16
#define SEARCHTEX_PITCH SEARCHTEX_WIDTH
#define SEARCHTEX_SIZE (SEARCHTEX_HEIGHT * SEARCHTEX_PITCH)

inline constexpr const unsigned char search_tex_png[] = {{
	{methods.format_buffer(buffer, 1)}
}};
""")

    run(areatex, "servers/rendering/renderer_rd/effects/smaa_area_tex.gen.h",
        [Node(ROOT / "thirdparty/smaa/AreaTex.png")])
    run(searchtex, "servers/rendering/renderer_rd/effects/smaa_search_tex.gen.h",
        [Node(ROOT / "thirdparty/smaa/SearchTex.png")])


def generate_shaders(gles3_builders, glsl_builders, env) -> int:
    count = 0

    def build_gles3(directory: Path):
        nonlocal count
        sources = sorted(p for p in directory.glob("*.glsl") if not p.name.endswith("_inc.glsl"))
        if sources:
            gles3_builders.build_gles3_headers([], [Node(p) for p in sources], env)
            count += len(sources)

    def build_rd(directory: Path):
        nonlocal count
        includes = []
        shaders = []
        for path in sorted(directory.glob("*.glsl")):
            if path.name.endswith("_inc.glsl"):
                includes.append(path)
            else:
                shaders.append(path)
        if includes:
            glsl_builders.build_raw_headers([], [Node(p) for p in includes], env)
            count += len(includes)
        if shaders:
            glsl_builders.build_rd_headers([], [Node(p) for p in shaders], env)
            count += len(shaders)
        for subdir in sorted(p for p in directory.iterdir() if p.is_dir()):
            build_rd(subdir)

    build_gles3(ROOT / "drivers/gles3/shaders")
    build_gles3(ROOT / "drivers/gles3/shaders/effects")
    build_rd(ROOT / "servers/rendering/renderer_rd/shaders")

    betsy = sorted((ROOT / "modules/betsy").glob("*.glsl"))
    if betsy:
        glsl_builders.build_raw_headers([], [Node(p) for p in betsy], env)
        count += len(betsy)

    lightmapper = sorted((ROOT / "modules/lightmapper_rd").glob("*.glsl"))
    if lightmapper:
        glsl_builders.build_raw_headers([], [Node(p) for p in lightmapper], env)
        count += len(lightmapper)
    return count


def generate_scu(config: dict, binary_dir: Path) -> None:
    import scu_builders

    max_includes = 8
    if cfg_bool(config, "dev_build", False):
        max_includes = 1024
    scu_limit = int(cfg(config, "scu_limit", "0"))
    if scu_limit > 0:
        max_includes = max(0, min(scu_limit, 1024))

    cwd = os.getcwd()
    os.chdir(ROOT)
    try:
        folders = scu_builders.generate_scu_files(max_includes)
    finally:
        os.chdir(cwd)

    if cfg_bool(config, "tests", False):
        # modules/gltf/tests/test_gltf_images.h includes primitive_meshes.cpp,
        # so test_main already compiles those definitions. Keep the file out of
        # the SCU unit to avoid duplicate symbols when tests are enabled.
        scu_dir = ROOT / "scene/resources/3d/.scu"
        excluded = '#include "scene/resources/3d/primitive_meshes.cpp"'
        for unit in scu_dir.glob("scu_*.gen.cpp"):
            lines = [line for line in unit.read_text(encoding="utf-8").splitlines()
                     if line.strip() != excluded]
            unit.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")

    (binary_dir / "godot_scu_dirs.txt").write_text(
        "\n".join(sorted(folders)) + "\n", encoding="utf-8"
    )


def main() -> int:
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--config", required=True, type=Path)
    args = parser.parse_args()
    config = read_config(args.config)
    generate(config)
    if cfg_bool(config, "scu_build", False):
        generate_scu(config, args.config.parent)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
