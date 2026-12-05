# Generated from modules/objectdb_profiler/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
    if(editor_build)
godot_add_object_library(godot_module_objectdb_profiler_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/snapshot_collector.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_panel.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/snapshot_data.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/class_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/node_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/object_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/refcounted_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/shared_controls.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/snapshot_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/summary_view.cpp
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
    if(editor_build)
godot_add_object_library(godot_module_objectdb_profiler_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/snapshot_collector.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_panel.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/snapshot_data.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/class_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/node_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/object_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/refcounted_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/shared_controls.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/snapshot_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/summary_view.cpp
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
    if(editor_build)
godot_add_object_library(godot_module_objectdb_profiler_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/snapshot_collector.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_panel.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/snapshot_data.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/class_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/node_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/object_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/refcounted_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/shared_controls.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/snapshot_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/summary_view.cpp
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
    if(editor_build)
godot_add_object_library(godot_module_objectdb_profiler_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/snapshot_collector.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_panel.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/snapshot_data.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/class_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/node_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/object_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/refcounted_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/shared_controls.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/snapshot_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/summary_view.cpp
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
    if(editor_build)
godot_add_object_library(godot_module_objectdb_profiler_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/snapshot_collector.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_panel.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/objectdb_profiler_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/snapshot_data.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/class_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/node_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/object_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/refcounted_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/shared_controls.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/snapshot_view.cpp
        ${GODOT_SOURCE_DIR}/modules/objectdb_profiler/editor/data_viewers/summary_view.cpp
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

