# Generated from platform/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_platform_android
    SOURCES
        ${GODOT_SOURCE_DIR}/platform/register_platform_apis.gen.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/jni_singleton.cpp
        ${GODOT_SOURCE_DIR}/platform/ios/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/visionos/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/web/api/api.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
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
godot_add_object_library(godot_platform_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/platform/register_platform_apis.gen.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/jni_singleton.cpp
        ${GODOT_SOURCE_DIR}/platform/ios/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/visionos/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/web/api/api.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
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
godot_add_object_library(godot_platform_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/platform/register_platform_apis.gen.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/jni_singleton.cpp
        ${GODOT_SOURCE_DIR}/platform/ios/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/visionos/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/web/api/api.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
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
godot_add_object_library(godot_platform_web
    SOURCES
        ${GODOT_SOURCE_DIR}/platform/register_platform_apis.gen.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/jni_singleton.cpp
        ${GODOT_SOURCE_DIR}/platform/ios/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/visionos/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/web/api/api.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_platform_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/platform/register_platform_apis.gen.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/android/api/jni_singleton.cpp
        ${GODOT_SOURCE_DIR}/platform/ios/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/visionos/api/api.cpp
        ${GODOT_SOURCE_DIR}/platform/web/api/api.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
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

