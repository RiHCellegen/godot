# Godot CMake build.
#
# This is a parallel build system to SCons. SCons remains the supported build
# for the repository; these files mirror its options and source lists.
#
#   cmake -S . -B build -G Ninja -Dplatform=linuxbsd -Dtarget=editor
#   cmake --build build

cmake_minimum_required(VERSION 3.24)

set(GODOT_SOURCE_DIR "${CMAKE_CURRENT_SOURCE_DIR}")
set(GODOT_BINARY_DIR "${CMAKE_CURRENT_BINARY_DIR}")

list(APPEND CMAKE_MODULE_PATH "${GODOT_SOURCE_DIR}/cmake")

include(GodotOptions)
include(GodotPlatform)

project(godot VERSION 4.8 LANGUAGES C CXX ASM)

include(GodotCompiler)
include(GodotHelpers)
include(GodotModules)

# Derived target properties, matching SConstruct.
if(target STREQUAL "editor")
    set(editor_build ON)
    set(debug_features ON)
elseif(target STREQUAL "template_debug")
    set(editor_build OFF)
    set(debug_features ON)
elseif(target STREQUAL "template_release")
    set(editor_build OFF)
    set(debug_features OFF)
else()
    message(FATAL_ERROR "Invalid target '${target}'. Use editor, template_debug, or template_release.")
endif()

if(target STREQUAL "editor")
    foreach(disable_option IN ITEMS disable_2d disable_3d disable_advanced_gui
            disable_physics_2d disable_physics_3d disable_navigation_2d disable_navigation_3d)
        if(${disable_option})
            message(FATAL_ERROR "${disable_option}=ON is only valid for export template builds.")
        endif()
    endforeach()
endif()

if(dev_mode)
    set(verbose ON)
    set(warnings extra CACHE STRING "" FORCE)
    set(werror ON)
    set(tests ON)
    set(strict_checks ON)
endif()
if(production)
    set(debug_symbols OFF CACHE BOOL "" FORCE)
    if(lto STREQUAL "auto")
        if(use_llvm)
            set(lto thin)
        else()
            set(lto full)
        endif()
    endif()
endif()

if(NOT library_type STREQUAL "executable")
    message(FATAL_ERROR "library_type=${library_type} is added in the build-variants milestone.")
endif()

find_package(Python3 3.10 COMPONENTS Interpreter REQUIRED)

godot_configure_languages()
godot_configure_compiler()

add_library(godot_common INTERFACE)
target_include_directories(godot_common INTERFACE
    "${GODOT_SOURCE_DIR}"
    "${GODOT_BINARY_DIR}"
    ${GODOT_PLATFORM_INCLUDE_DIRS}
    "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
    "${GODOT_SOURCE_DIR}/thirdparty/libpng"
    "${GODOT_SOURCE_DIR}/thirdparty/glad"
    "${GODOT_SOURCE_DIR}/thirdparty/volk"
    "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
    "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
    "${GODOT_SOURCE_DIR}/thirdparty/zstd"
    "${GODOT_SOURCE_DIR}/thirdparty/zlib"
    "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
    "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)
target_compile_definitions(godot_common INTERFACE ${GODOT_PLATFORM_DEFINES})

# Output naming, matching SConstruct.
set(GODOT_PROGRAM_SUFFIX ".${platform}.${target}")
if(dev_build)
    string(APPEND GODOT_PROGRAM_SUFFIX ".dev")
endif()
if(precision STREQUAL "double")
    string(APPEND GODOT_PROGRAM_SUFFIX ".double")
endif()
string(APPEND GODOT_PROGRAM_SUFFIX ".${arch}")
if(NOT threads)
    string(APPEND GODOT_PROGRAM_SUFFIX ".nothreads")
endif()
if(NOT extra_suffix STREQUAL "")
    string(APPEND GODOT_PROGRAM_SUFFIX ".${extra_suffix}")
endif()

# Code generation configuration consumed by cmake/GenerateFiles.py.
set(GODOT_GENERATION_CONFIG
    "platform=${platform}\n"
    "target=${target}\n"
    "editor_build=${editor_build}\n"
    "dev_build=${dev_build}\n"
    "production=${production}\n"
    "precision=${precision}\n"
    "no_editor_splash=${no_editor_splash}\n"
    "builtin_certs=${builtin_certs}\n"
    "builtin_icu4c=${builtin_icu4c}\n"
    "wayland=${wayland}\n"
    "use_sowrap=${use_sowrap}\n"
    "system_certs_path=${system_certs_path}\n"
    "build_profile=${build_profile}\n"
    "profiler=${profiler}\n"
    "profiler_sample_callstack=${profiler_sample_callstack}\n"
    "profiler_track_memory=${profiler_track_memory}\n"
    "profiler_record_on_demand=${profiler_record_on_demand}\n"
)
foreach(module IN LISTS GODOT_ENABLED_MODULES)
    string(APPEND GODOT_GENERATION_CONFIG "module=${module}\n")
endforeach()
foreach(module IN LISTS GODOT_ALL_MODULES)
    string(APPEND GODOT_GENERATION_CONFIG "all_module=${module}\n")
endforeach()
file(WRITE "${GODOT_BINARY_DIR}/godot_cmake_config.txt" "${GODOT_GENERATION_CONFIG}")

execute_process(
    COMMAND "${Python3_EXECUTABLE}" "${GODOT_SOURCE_DIR}/cmake/GenerateFiles.py"
            --config "${GODOT_BINARY_DIR}/godot_cmake_config.txt"
    RESULT_VARIABLE GODOT_GENERATION_RESULT
    OUTPUT_VARIABLE GODOT_GENERATION_OUTPUT
    ERROR_VARIABLE GODOT_GENERATION_ERROR
)
if(NOT GODOT_GENERATION_RESULT EQUAL 0)
    message(FATAL_ERROR "Generated file step failed:\n${GODOT_GENERATION_OUTPUT}\n${GODOT_GENERATION_ERROR}")
endif()
message(STATUS "${GODOT_GENERATION_OUTPUT}")

if(compiledb)
    set(CMAKE_EXPORT_COMPILE_COMMANDS ON)
endif()

add_subdirectory(core)
add_subdirectory(servers)
add_subdirectory(scene)
if(editor_build)
    add_subdirectory(editor)
endif()
add_subdirectory(drivers)
add_subdirectory(platform)
add_subdirectory(modules)
if(tests)
    message(STATUS "tests=ON is added in the build-variants milestone; skipping tests for now.")
endif()
add_subdirectory(main)
add_subdirectory("platform/${platform}")

if(DEFINED GODOT_PLATFORM_LINK_DIRS AND GODOT_PLATFORM_LINK_DIRS)
    target_link_directories(godot PRIVATE ${GODOT_PLATFORM_LINK_DIRS})
endif()

message(STATUS "Godot ${target} for ${platform}/${arch}, suffix ${GODOT_PROGRAM_SUFFIX}")
