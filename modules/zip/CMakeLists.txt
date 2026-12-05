# Generated from modules/zip/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_zip
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/zip/register_types.cpp
        ${GODOT_SOURCE_DIR}/modules/zip/zip_packer.cpp
        ${GODOT_SOURCE_DIR}/modules/zip/zip_reader.cpp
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
    file(GLOB GODOT_ZIP_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/zip/tests/*.cpp"
    )
    target_sources(godot_module_zip PRIVATE ${GODOT_ZIP_TEST_SOURCES})
endif()

