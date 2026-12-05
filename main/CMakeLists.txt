# Generated from main/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_main_android
    SOURCES
        ${GODOT_SOURCE_DIR}/main/main.cpp
        ${GODOT_SOURCE_DIR}/main/main_timer_sync.cpp
        ${GODOT_SOURCE_DIR}/main/performance.cpp
        ${GODOT_SOURCE_DIR}/main/steam_tracker.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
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
godot_add_object_library(godot_main_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/main/main.cpp
        ${GODOT_SOURCE_DIR}/main/main_timer_sync.cpp
        ${GODOT_SOURCE_DIR}/main/performance.cpp
        ${GODOT_SOURCE_DIR}/main/steam_tracker.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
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
godot_add_object_library(godot_main_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/main/main.cpp
        ${GODOT_SOURCE_DIR}/main/main_timer_sync.cpp
        ${GODOT_SOURCE_DIR}/main/performance.cpp
        ${GODOT_SOURCE_DIR}/main/steam_tracker.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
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
godot_add_object_library(godot_main_web
    SOURCES
        ${GODOT_SOURCE_DIR}/main/main.cpp
        ${GODOT_SOURCE_DIR}/main/main_timer_sync.cpp
        ${GODOT_SOURCE_DIR}/main/performance.cpp
        ${GODOT_SOURCE_DIR}/main/steam_tracker.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_main_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/main/main.cpp
        ${GODOT_SOURCE_DIR}/main/main_timer_sync.cpp
        ${GODOT_SOURCE_DIR}/main/performance.cpp
        ${GODOT_SOURCE_DIR}/main/steam_tracker.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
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

