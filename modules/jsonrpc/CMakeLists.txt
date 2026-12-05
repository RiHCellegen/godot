# Generated from modules/jsonrpc/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_jsonrpc
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/jsonrpc/jsonrpc.cpp
        ${GODOT_SOURCE_DIR}/modules/jsonrpc/register_types.cpp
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

if(tests)
    file(GLOB GODOT_JSONRPC_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/jsonrpc/tests/*.cpp"
    )
    target_sources(godot_module_jsonrpc PRIVATE ${GODOT_JSONRPC_TEST_SOURCES})
endif()

