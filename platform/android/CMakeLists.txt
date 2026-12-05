# Generated from platform/android/SCsub. Update this file when source lists change.

add_library(godot SHARED
    ${GODOT_SOURCE_DIR}/platform/android/os_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/android_input_handler.cpp
    ${GODOT_SOURCE_DIR}/platform/android/file_access_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/file_access_filesystem_jandroid.cpp
    ${GODOT_SOURCE_DIR}/platform/android/audio_driver_opensl.cpp
    ${GODOT_SOURCE_DIR}/platform/android/dir_access_jandroid.cpp
    ${GODOT_SOURCE_DIR}/platform/android/tts_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/thread_jandroid.cpp
    ${GODOT_SOURCE_DIR}/platform/android/net_socket_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/java_godot_lib_jni.cpp
    ${GODOT_SOURCE_DIR}/platform/android/java_class_wrapper.cpp
    ${GODOT_SOURCE_DIR}/platform/android/java_godot_wrapper.cpp
    ${GODOT_SOURCE_DIR}/platform/android/java_godot_view_wrapper.cpp
    ${GODOT_SOURCE_DIR}/platform/android/java_godot_io_wrapper.cpp
    ${GODOT_SOURCE_DIR}/platform/android/jni_utils.cpp
    ${GODOT_SOURCE_DIR}/platform/android/android_keys_utils.cpp
    ${GODOT_SOURCE_DIR}/platform/android/display_server_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/plugin/godot_plugin_jni.cpp
    ${GODOT_SOURCE_DIR}/platform/android/rendering_context_driver_vulkan_android.cpp
    ${GODOT_SOURCE_DIR}/platform/android/variant/callable_jni.cpp
    ${GODOT_SOURCE_DIR}/platform/android/dialog_utils_jni.cpp
    ${GODOT_SOURCE_DIR}/platform/android/editor/game_menu_utils_jni.cpp
    ${GODOT_SOURCE_DIR}/platform/android/editor/editor_utils_jni.cpp
    ${GODOT_SOURCE_DIR}/thirdparty/misc/ifaddrs-android.cc
)

godot_link_object_libraries(godot)
target_link_libraries(godot PRIVATE godot_common ${GODOT_PLATFORM_LINK_LIBS})
target_compile_definitions(godot PRIVATE
    "CLIPPER2_ENABLED"
    "ZSTD_STATIC_LINKING_ONLY"
)
target_include_directories(godot PRIVATE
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
set_target_properties(godot PROPERTIES
    OUTPUT_NAME godot
    SUFFIX "${GODOT_PROGRAM_SUFFIX}.so"
    LIBRARY_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
    RUNTIME_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
)
