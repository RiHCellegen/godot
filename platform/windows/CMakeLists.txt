# Generated from platform/windows/SCsub. Update this file when source lists change.

add_executable(godot
    "${GODOT_SOURCE_DIR}/platform/windows/godot_windows.cpp"
    ${GODOT_SOURCE_DIR}/platform/windows/cpu_feature_validation.c
    ${GODOT_SOURCE_DIR}/platform/windows/os_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/display_server_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/key_mapping_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/windows_terminal_logger.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/windows_utils.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/native_menu_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/gl_manager_windows_native.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/wgl_detect_version.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/rendering_context_driver_vulkan_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/drop_target_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/winrt_utils.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/tts_windows.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/tts_driver_sapi.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/tts_driver_onecore.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/crash_handler_windows_signal.cpp
    ${GODOT_SOURCE_DIR}/platform/windows/godot_res.rc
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
    "${GODOT_SOURCE_DIR}/thirdparty/glad"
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
    SUFFIX "${GODOT_PROGRAM_SUFFIX}.exe"
    WIN32_EXECUTABLE TRUE
    RUNTIME_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
)
