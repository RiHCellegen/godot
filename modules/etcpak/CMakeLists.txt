# Generated from modules/etcpak/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_etcpak_android
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/DecodeRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Dither.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessDxtc.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Tables.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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

godot_add_object_library(godot_module_etcpak_android_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_compress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_decompress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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
godot_add_object_library(godot_module_etcpak_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/DecodeRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Dither.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessDxtc.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Tables.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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

godot_add_object_library(godot_module_etcpak_linuxbsd_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_compress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_decompress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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
godot_add_object_library(godot_module_etcpak_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/DecodeRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Dither.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessDxtc.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Tables.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_etcpak_macos_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_compress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_decompress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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
godot_add_object_library(godot_module_etcpak_web
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/DecodeRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Dither.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessDxtc.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Tables.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_etcpak_web_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_compress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_decompress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_etcpak_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/DecodeRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Dither.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessDxtc.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/ProcessRGB.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/etcpak/Tables.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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

godot_add_object_library(godot_module_etcpak_windows_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_compress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/image_decompress_etcpak.cpp
        ${GODOT_SOURCE_DIR}/modules/etcpak/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "$<$<BOOL:${editor_build}>:ETCPAK_COMPRESS_ENABLED>"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/etcpak"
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

