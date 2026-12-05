# Generated from modules/upnp/SCsub. Update this file when source lists change.

if(platform STREQUAL "linuxbsd")
godot_add_object_library(godot_module_upnp_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/igd_desc_parse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/miniupnpc.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minixml.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minisoap.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minissdpc.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/miniwget.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpcommands.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpdev.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpreplyparse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/connecthostport.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/portlistingparse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/receivedata.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/addr_is_reserved.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MINIUPNP_STATICLIB"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include/miniupnpc"
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include"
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

godot_add_object_library(godot_module_upnp_linuxbsd_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/upnp/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device_miniupnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_miniupnp.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MINIUPNP_STATICLIB"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include"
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

if(platform STREQUAL "web")
godot_add_object_library(godot_module_upnp_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/upnp/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device_miniupnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_miniupnp.cpp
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
godot_add_object_library(godot_module_upnp_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/igd_desc_parse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/miniupnpc.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minixml.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minisoap.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/minissdpc.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/miniwget.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpcommands.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpdev.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/upnpreplyparse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/connecthostport.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/portlistingparse.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/receivedata.c
        ${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/src/addr_is_reserved.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MINIUPNP_STATICLIB"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include/miniupnpc"
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include"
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

godot_add_object_library(godot_module_upnp_windows_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/upnp/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_device_miniupnp.cpp
        ${GODOT_SOURCE_DIR}/modules/upnp/upnp_miniupnp.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MINIUPNP_STATICLIB"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/miniupnpc/include"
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

