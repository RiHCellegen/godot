# Generated from modules/zip/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_zip_android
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
godot_add_object_library(godot_module_zip_linuxbsd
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

endif()

if(platform STREQUAL "macos")
godot_add_object_library(godot_module_zip_macos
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
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "web")
godot_add_object_library(godot_module_zip_web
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
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_zip_windows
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

endif()

if(tests)
    file(GLOB GODOT_ZIP_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/zip/tests/*.cpp"
    )
    if(TARGET godot_module_zip)
        target_sources(godot_module_zip PRIVATE ${GODOT_ZIP_TEST_SOURCES})
    elseif(TARGET godot_module_zip_${platform}_editor)
        target_sources(godot_module_zip_${platform}_editor PRIVATE ${GODOT_ZIP_TEST_SOURCES})
    elseif(TARGET godot_module_zip_${platform})
        target_sources(godot_module_zip_${platform} PRIVATE ${GODOT_ZIP_TEST_SOURCES})
    endif()
endif()

