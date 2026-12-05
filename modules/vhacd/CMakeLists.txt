# Generated from modules/vhacd/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_vhacd_android
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdManifoldMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/FloatMath.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdICHull.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdVolume.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD-ASYNC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btAlignedAllocator.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdRaycastMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btConvexHullComputer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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

godot_add_object_library(godot_module_vhacd_android_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/vhacd/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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
godot_add_object_library(godot_module_vhacd_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdManifoldMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/FloatMath.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdICHull.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdVolume.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD-ASYNC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btAlignedAllocator.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdRaycastMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btConvexHullComputer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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

godot_add_object_library(godot_module_vhacd_linuxbsd_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/vhacd/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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
godot_add_object_library(godot_module_vhacd_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdManifoldMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/FloatMath.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdICHull.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdVolume.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD-ASYNC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btAlignedAllocator.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdRaycastMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btConvexHullComputer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_vhacd_macos_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/vhacd/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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
godot_add_object_library(godot_module_vhacd_web
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdManifoldMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/FloatMath.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdICHull.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdVolume.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD-ASYNC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btAlignedAllocator.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdRaycastMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btConvexHullComputer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

godot_add_object_library(godot_module_vhacd_web_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/vhacd/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_vhacd_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdManifoldMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/FloatMath.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdICHull.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdVolume.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD-ASYNC.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btAlignedAllocator.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/vhacdRaycastMesh.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/VHACD.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/vhacd/src/btConvexHullComputer.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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

godot_add_object_library(godot_module_vhacd_windows_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/vhacd/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/vhacd/inc"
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

