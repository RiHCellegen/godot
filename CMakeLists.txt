# Godot CMake build.
#
# This is a parallel build system to SCons. SCons remains the supported build
# for the repository; these files mirror its options and source lists.
#
#   cmake -S . -B build -G Ninja -Dplatform=linuxbsd -Dtarget=editor
#   cmake/build.sh build

cmake_minimum_required(VERSION 3.24)

set(GODOT_SOURCE_DIR "${CMAKE_CURRENT_SOURCE_DIR}")
set(GODOT_BINARY_DIR "${CMAKE_CURRENT_BINARY_DIR}")

list(APPEND CMAKE_MODULE_PATH "${GODOT_SOURCE_DIR}/cmake")

include(GodotOptions)

# Feature build profile: applies disabled_build_options overrides before any
# derived option or platform default is read. Mirrors SConstruct.
if(build_profile)
    if(NOT IS_ABSOLUTE "${build_profile}")
        set(build_profile "${GODOT_SOURCE_DIR}/${build_profile}" CACHE STRING "" FORCE)
    endif()
    if(NOT EXISTS "${build_profile}")
        message(FATAL_ERROR "Feature build profile not found: ${build_profile}")
    endif()
    file(READ "${build_profile}" _godot_profile_json)
    string(JSON _godot_profile_count ERROR_VARIABLE _godot_profile_error
        LENGTH "${_godot_profile_json}" "disabled_build_options")
    if(NOT _godot_profile_error)
        math(EXPR _godot_profile_last "${_godot_profile_count} - 1")
        foreach(_godot_profile_index RANGE ${_godot_profile_last})
            string(JSON _godot_profile_key MEMBER "${_godot_profile_json}"
                "disabled_build_options" ${_godot_profile_index})
            string(JSON _godot_profile_value GET "${_godot_profile_json}"
                "disabled_build_options" "${_godot_profile_key}")
            set(${_godot_profile_key} "${_godot_profile_value}" CACHE STRING
                "Overridden by build profile" FORCE)
        endforeach()
    endif()
endif()

include(GodotPlatform)

project(godot VERSION 4.8 LANGUAGES C CXX)

if(NOT platform STREQUAL "web")
    enable_language(ASM)
endif()
if(platform STREQUAL "windows")
    enable_language(RC)
endif()
if(platform MATCHES "^(macos|ios|visionos)$")
    enable_language(OBJC)
    enable_language(OBJCXX)
endif()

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
endif()

if(NOT library_type STREQUAL "executable" AND NOT platform STREQUAL "linuxbsd")
    message(FATAL_ERROR "Library builds for platform '${platform}' are not implemented yet.")
endif()

if(verbose)
    set(CMAKE_VERBOSE_MAKEFILE ON)
endif()

find_package(Python3 3.10 COMPONENTS Interpreter REQUIRED)

godot_configure_languages()
godot_configure_compiler()

if(c_compiler_launcher)
    set(CMAKE_C_COMPILER_LAUNCHER "${c_compiler_launcher}")
endif()
if(cpp_compiler_launcher)
    set(CMAKE_CXX_COMPILER_LAUNCHER "${cpp_compiler_launcher}")
endif()

# Compile gate for cmake/build.sh: holds new compiles back while physical RAM
# is short. Inert unless GODOT_BUILD_STATE is set by that script.
if(CMAKE_HOST_UNIX AND EXISTS "/proc/meminfo")
    get_property(_rule_launcher GLOBAL PROPERTY RULE_LAUNCH_COMPILE)
    if(NOT _rule_launcher)
        set_property(GLOBAL PROPERTY RULE_LAUNCH_COMPILE
            "${GODOT_SOURCE_DIR}/cmake/memgate.sh")
    endif()
endif()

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
if(use_llvm)
    string(APPEND GODOT_PROGRAM_SUFFIX ".llvm")
endif()
if(NOT extra_suffix STREQUAL "")
    string(APPEND GODOT_PROGRAM_SUFFIX ".${extra_suffix}")
endif()
if(use_ubsan OR use_asan OR use_lsan OR use_tsan OR use_msan)
    string(APPEND GODOT_PROGRAM_SUFFIX ".san")
endif()

# Code generation configuration consumed by cmake/GenerateFiles.py.
set(GODOT_GENERATION_CONFIG "")
string(APPEND GODOT_GENERATION_CONFIG "platform=${platform}\n")
string(APPEND GODOT_GENERATION_CONFIG "target=${target}\n")
string(APPEND GODOT_GENERATION_CONFIG "editor_build=${editor_build}\n")
string(APPEND GODOT_GENERATION_CONFIG "dev_build=${dev_build}\n")
string(APPEND GODOT_GENERATION_CONFIG "production=${production}\n")
string(APPEND GODOT_GENERATION_CONFIG "precision=${precision}\n")
string(APPEND GODOT_GENERATION_CONFIG "no_editor_splash=${no_editor_splash}\n")
string(APPEND GODOT_GENERATION_CONFIG "builtin_certs=${builtin_certs}\n")
string(APPEND GODOT_GENERATION_CONFIG "builtin_icu4c=${builtin_icu4c}\n")
string(APPEND GODOT_GENERATION_CONFIG "wayland=${wayland}\n")
string(APPEND GODOT_GENERATION_CONFIG "use_sowrap=${use_sowrap}\n")
string(APPEND GODOT_GENERATION_CONFIG "system_certs_path=${system_certs_path}\n")
string(APPEND GODOT_GENERATION_CONFIG "build_profile=${build_profile}\n")
string(APPEND GODOT_GENERATION_CONFIG "profiler=${profiler}\n")
string(APPEND GODOT_GENERATION_CONFIG "profiler_sample_callstack=${profiler_sample_callstack}\n")
string(APPEND GODOT_GENERATION_CONFIG "profiler_track_memory=${profiler_track_memory}\n")
string(APPEND GODOT_GENERATION_CONFIG "profiler_record_on_demand=${profiler_record_on_demand}\n")
string(APPEND GODOT_GENERATION_CONFIG "tests=${tests}\n")
string(APPEND GODOT_GENERATION_CONFIG "scu_build=${scu_build}\n")
string(APPEND GODOT_GENERATION_CONFIG "scu_limit=${scu_limit}\n")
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

if(scu_build)
    file(STRINGS "${GODOT_BINARY_DIR}/godot_scu_dirs.txt" GODOT_SCU_DIRS)
endif()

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
    add_subdirectory(tests)
endif()
add_subdirectory(main)
add_subdirectory("platform/${platform}")

if(DEFINED GODOT_PLATFORM_LINK_DIRS AND GODOT_PLATFORM_LINK_DIRS)
    target_link_directories(godot PRIVATE ${GODOT_PLATFORM_LINK_DIRS})
endif()

message(STATUS "Godot ${target} for ${platform}/${arch}, suffix ${GODOT_PROGRAM_SUFFIX}")
