# Generated from modules/tinyexr/SCsub. Update this file when source lists change.

godot_add_object_library(godot_module_tinyexr
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/tinyexr/image_loader_tinyexr.cpp
        ${GODOT_SOURCE_DIR}/modules/tinyexr/image_saver_tinyexr.cpp
        ${GODOT_SOURCE_DIR}/modules/tinyexr/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "TINYEXR_USE_THREAD"
        "TINYEXR_USE_MINIZ=0"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/tinyexr"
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

godot_add_object_library(godot_module_tinyexr_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/tinyexr/tinyexr.cc
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "TINYEXR_USE_THREAD"
        "TINYEXR_USE_MINIZ=0"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/tinyexr"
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

