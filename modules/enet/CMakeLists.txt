# Generated from modules/enet/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_enet
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/enet/enet_godot.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/enet/callbacks.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/compress.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/host.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/list.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/packet.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/peer.c
        ${GODOT_SOURCE_DIR}/thirdparty/enet/protocol.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "GODOT_ENET"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/enet"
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

godot_add_object_library(godot_module_enet_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/enet/enet_connection.cpp
        ${GODOT_SOURCE_DIR}/modules/enet/enet_multiplayer_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/enet/enet_packet_peer.cpp
        ${GODOT_SOURCE_DIR}/modules/enet/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "GODOT_ENET"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/enet"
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

