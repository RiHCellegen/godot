# Generated from modules/tilemap/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_tilemap
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/tilemap/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/tile_map.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/tile_map_layer.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/tile_set.cpp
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
godot_add_object_library(godot_module_tilemap_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/atlas_merging_dialog.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_atlas_view.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_data_editors.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_map_layer_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_proxies_manager_dialog.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_set_atlas_source_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_set_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tile_set_scenes_collection_source_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/tilemap/editor/tiles_editor_plugin.cpp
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

