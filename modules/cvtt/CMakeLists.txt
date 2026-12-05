# Generated from modules/cvtt/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
    if(editor_build)
godot_add_object_library(godot_module_cvtt_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_API.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_ETC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC67.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_IndexSelector.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC6H_IO.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_S3TC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC7_PrioData.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_SingleFile.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BCCommon.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_Util.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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

godot_add_object_library(godot_module_cvtt_android_editor_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/cvtt/image_compress_cvtt.cpp
        ${GODOT_SOURCE_DIR}/modules/cvtt/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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
    if(editor_build)
godot_add_object_library(godot_module_cvtt_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_API.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_ETC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC67.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_IndexSelector.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC6H_IO.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_S3TC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC7_PrioData.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_SingleFile.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BCCommon.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_Util.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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

godot_add_object_library(godot_module_cvtt_linuxbsd_editor_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/cvtt/image_compress_cvtt.cpp
        ${GODOT_SOURCE_DIR}/modules/cvtt/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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
    if(editor_build)
godot_add_object_library(godot_module_cvtt_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_API.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_ETC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC67.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_IndexSelector.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC6H_IO.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_S3TC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC7_PrioData.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_SingleFile.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BCCommon.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_Util.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_cvtt_macos_editor_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/cvtt/image_compress_cvtt.cpp
        ${GODOT_SOURCE_DIR}/modules/cvtt/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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
    if(editor_build)
godot_add_object_library(godot_module_cvtt_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_API.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_ETC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC67.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_IndexSelector.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC6H_IO.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_S3TC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC7_PrioData.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_SingleFile.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BCCommon.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_Util.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_cvtt_web_editor_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/cvtt/image_compress_cvtt.cpp
        ${GODOT_SOURCE_DIR}/modules/cvtt/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "windows")
    if(editor_build)
godot_add_object_library(godot_module_cvtt_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_API.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_ETC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC67.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_IndexSelector.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC6H_IO.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_S3TC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BC7_PrioData.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_SingleFile.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_BCCommon.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/cvtt/ConvectionKernels_Util.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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

godot_add_object_library(godot_module_cvtt_windows_editor_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/cvtt/image_compress_cvtt.cpp
        ${GODOT_SOURCE_DIR}/modules/cvtt/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/cvtt"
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

