# Generated from modules/webrtc/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_webrtc_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webrtc/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_js.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_js.cpp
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

if(platform STREQUAL "linuxbsd")
godot_add_object_library(godot_module_webrtc_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webrtc/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_js.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_js.cpp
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

if(platform STREQUAL "macos")
godot_add_object_library(godot_module_webrtc_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webrtc/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_js.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_js.cpp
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

if(platform STREQUAL "web")
godot_add_object_library(godot_module_webrtc_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webrtc/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_js.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_js.cpp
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

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_webrtc_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webrtc/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_data_channel_js.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_extension.cpp
        ${GODOT_SOURCE_DIR}/modules/webrtc/webrtc_peer_connection_js.cpp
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

