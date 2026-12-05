# Helpers shared by the per-directory CMakeLists files.

include_guard(GLOBAL)

function(godot_add_object_library target)
    cmake_parse_arguments(ARG "" "WARNINGS" "SOURCES;DEFINES;INCLUDES" ${ARGN})
    if(NOT ARG_SOURCES)
        return()
    endif()
    if(scu_build)
        # Reuse the SCons SCU generator output: replace globbed sources in an
        # SCU folder with its generated scu_*.gen.cpp units. Generated sources
        # and non-C++ files stay as-is, matching add_source_files_scu().
        set(scu_sources)
        foreach(source IN LISTS ARG_SOURCES)
            get_filename_component(source_dir "${source}" DIRECTORY)
            get_filename_component(source_name "${source}" NAME)
            file(RELATIVE_PATH source_rel_dir "${GODOT_SOURCE_DIR}" "${source_dir}")
            # test_main.cpp includes this file through test_gltf_images.h, so
            # it must be compiled normally while tests are enabled.
            if(tests AND source_rel_dir STREQUAL "scene/resources/3d"
                    AND source_name STREQUAL "primitive_meshes.cpp")
                list(APPEND scu_sources "${source}")
            elseif(source_rel_dir IN_LIST GODOT_SCU_DIRS
                    AND source_name MATCHES "\\.cpp$"
                    AND NOT source_name MATCHES "\\.gen\\.cpp$")
                file(GLOB scu_units CONFIGURE_DEPENDS "${source_dir}/.scu/scu_*.gen.cpp")
                list(APPEND scu_sources ${scu_units})
            else()
                list(APPEND scu_sources "${source}")
            endif()
        endforeach()
        list(REMOVE_DUPLICATES scu_sources)
        set(ARG_SOURCES ${scu_sources})
    endif()
    add_library(${target} STATIC ${ARG_SOURCES})
    target_link_libraries(${target} PRIVATE godot_common)
    if(ARG_DEFINES)
        # These are target-wide defines supplied by GodotCompiler based on
        # target/dev/editor settings. Source lists were captured from the
        # editor build, so drop their stale copies here.
        set(target_defines ${ARG_DEFINES})
        list(REMOVE_ITEM target_defines
            TOOLS_ENABLED DEBUG_ENABLED NDEBUG DEV_ENABLED
            ENGINE_UPDATE_CHECK_ENABLED NO_EDITOR_SPLASH
            OVERRIDE_ENABLED OVERRIDE_PATH_ENABLED LIBGODOT_ENABLED SIZE_EXTRA
            STEAMAPI_ENABLED
        )
        target_compile_definitions(${target} PRIVATE ${target_defines})
    endif()
    if(ARG_INCLUDES)
        target_include_directories(${target} PRIVATE ${ARG_INCLUDES})
    endif()
    if(ARG_WARNINGS STREQUAL "OFF")
        target_compile_options(${target} PRIVATE -w)
    endif()
    set_target_properties(${target} PROPERTIES POSITION_INDEPENDENT_CODE ON)
    set_property(GLOBAL APPEND PROPERTY GODOT_OBJECT_LIBRARIES ${target})
endfunction()

function(godot_add_component name)
    godot_add_object_library(godot_${name} ${ARGN})
endfunction()

function(godot_add_module name)
    godot_add_object_library(godot_module_${name} DEFINES GODOT_MODULE ${ARGN})
endfunction()

function(godot_add_thirdparty_library name)
    godot_add_object_library(godot_${name} WARNINGS OFF ${ARGN})
endfunction()

function(godot_link_object_libraries executable)
    get_property(libs GLOBAL PROPERTY GODOT_OBJECT_LIBRARIES)
    list(REVERSE libs)
    if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
        target_link_libraries(${executable} PRIVATE -Wl,--start-group ${libs} -Wl,--end-group)
    else()
        target_link_libraries(${executable} PRIVATE ${libs})
    endif()
endfunction()
