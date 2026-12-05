# Generated from modules/webxr/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_webxr
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/webxr/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/webxr/webxr_interface.cpp
        ${GODOT_SOURCE_DIR}/modules/webxr/webxr_interface_js.cpp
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

