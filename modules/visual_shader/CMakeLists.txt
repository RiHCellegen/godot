# Generated from modules/visual_shader/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_visual_shader_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/shader_graph.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader_group.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_particle_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_sdf_nodes.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_visual_shader_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_language_plugin.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "linuxbsd")
godot_add_object_library(godot_module_visual_shader_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/shader_graph.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader_group.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_particle_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_sdf_nodes.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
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

    if(editor_build)
godot_add_object_library(godot_module_visual_shader_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_language_plugin.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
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

    endif()

endif()

if(platform STREQUAL "macos")
godot_add_object_library(godot_module_visual_shader_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/shader_graph.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader_group.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_particle_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_sdf_nodes.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_visual_shader_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_language_plugin.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "web")
godot_add_object_library(godot_module_visual_shader_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/shader_graph.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader_group.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_particle_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_sdf_nodes.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_visual_shader_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_language_plugin.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_visual_shader_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/shader_graph.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/visual_shader_group.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_particle_nodes.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/vs_nodes/visual_shader_sdf_nodes.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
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

    if(editor_build)
godot_add_object_library(godot_module_visual_shader_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/visual_shader/editor/visual_shader_language_plugin.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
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

    endif()

endif()

