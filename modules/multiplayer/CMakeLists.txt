# Generated from modules/multiplayer/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_multiplayer_android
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
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_multiplayer_android_editor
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
godot_add_object_library(godot_module_multiplayer_linuxbsd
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
godot_add_object_library(godot_module_multiplayer_linuxbsd_editor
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

endif()

if(platform STREQUAL "macos")
godot_add_object_library(godot_module_multiplayer_macos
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
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_multiplayer_macos_editor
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
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "web")
godot_add_object_library(godot_module_multiplayer_web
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
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    if(editor_build)
godot_add_object_library(godot_module_multiplayer_web_editor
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
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_multiplayer_windows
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
godot_add_object_library(godot_module_multiplayer_windows_editor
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

endif()

if(tests)
    file(GLOB GODOT_MULTIPLAYER_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/multiplayer/tests/*.cpp"
    )
    if(TARGET godot_module_multiplayer)
        target_sources(godot_module_multiplayer PRIVATE ${GODOT_MULTIPLAYER_TEST_SOURCES})
    elseif(TARGET godot_module_multiplayer_${platform}_editor)
        target_sources(godot_module_multiplayer_${platform}_editor PRIVATE ${GODOT_MULTIPLAYER_TEST_SOURCES})
    elseif(TARGET godot_module_multiplayer_${platform})
        target_sources(godot_module_multiplayer_${platform} PRIVATE ${GODOT_MULTIPLAYER_TEST_SOURCES})
    endif()
endif()

