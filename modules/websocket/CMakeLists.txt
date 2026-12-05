# Generated from modules/websocket/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_websocket_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/emws_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/remote_debugger_peer_websocket.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/wsl_peer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

godot_add_object_library(godot_module_websocket_android_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_net.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_event.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_queue.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_frame.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_websocket_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/editor/editor_debugger_server_websocket.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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
godot_add_object_library(godot_module_websocket_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/emws_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/remote_debugger_peer_websocket.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/wsl_peer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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

godot_add_object_library(godot_module_websocket_linuxbsd_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_net.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_event.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_queue.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_frame.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_websocket_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/editor/editor_debugger_server_websocket.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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
godot_add_object_library(godot_module_websocket_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/emws_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/remote_debugger_peer_websocket.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/wsl_peer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

godot_add_object_library(godot_module_websocket_macos_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_net.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_event.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_queue.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_frame.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_websocket_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/editor/editor_debugger_server_websocket.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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
godot_add_object_library(godot_module_websocket_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/emws_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/remote_debugger_peer_websocket.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/wsl_peer.cpp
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
godot_add_object_library(godot_module_websocket_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/editor/editor_debugger_server_websocket.cpp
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
godot_add_object_library(godot_module_websocket_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/emws_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/remote_debugger_peer_websocket.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/websocket_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/websocket/wsl_peer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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

godot_add_object_library(godot_module_websocket_windows_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_net.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_event.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_queue.c
        ${GODOT_SOURCE_DIR}/thirdparty/wslay/wslay_frame.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_websocket_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/websocket/editor/editor_debugger_server_websocket.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "HAVE_CONFIG_H"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/wslay"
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

