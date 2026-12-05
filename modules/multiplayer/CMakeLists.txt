# Generated from modules/multiplayer/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_multiplayer
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/multiplayer/multiplayer_debugger.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/multiplayer_spawner.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/multiplayer_synchronizer.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/scene_cache_interface.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/scene_multiplayer.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/scene_replication_config.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/scene_replication_interface.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/scene_rpc_interface.cpp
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
godot_add_object_library(godot_module_multiplayer_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/multiplayer/editor/editor_network_profiler.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/editor/multiplayer_editor_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/multiplayer/editor/replication_editor.cpp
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

if(tests)
    file(GLOB GODOT_MULTIPLAYER_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/multiplayer/tests/*.cpp"
    )
    target_sources(godot_module_multiplayer PRIVATE ${GODOT_MULTIPLAYER_TEST_SOURCES})
endif()

