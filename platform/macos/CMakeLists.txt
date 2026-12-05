# Generated from platform/macos/SCsub. Update this file when source lists change.

add_executable(godot
    ${GODOT_SOURCE_DIR}/platform/macos/os_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_application.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_application_delegate.mm
    ${GODOT_SOURCE_DIR}/platform/macos/crash_handler_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/display_server_macos_base.mm
    ${GODOT_SOURCE_DIR}/platform/macos/display_server_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_button_view.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_content_view.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_core_cursor.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_status_item.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_window_delegate.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_window.mm
    ${GODOT_SOURCE_DIR}/platform/macos/key_mapping_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_menu_delegate.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_menu_item.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_open_save_delegate.mm
    ${GODOT_SOURCE_DIR}/platform/macos/native_menu_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/dir_access_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/tts_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/rendering_context_driver_vulkan_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/gl_manager_macos_legacy.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_progress_view.mm
    ${GODOT_SOURCE_DIR}/platform/macos/display_server_macos_embedded.mm
    ${GODOT_SOURCE_DIR}/platform/macos/embedded_debugger.mm
    ${GODOT_SOURCE_DIR}/platform/macos/embedded_gl_manager.mm
    ${GODOT_SOURCE_DIR}/platform/macos/editor/embedded_game_view_plugin.mm
    ${GODOT_SOURCE_DIR}/platform/macos/editor/embedded_process_macos.mm
    ${GODOT_SOURCE_DIR}/platform/macos/godot_main_macos.mm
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
    "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
    "${GODOT_SOURCE_DIR}/thirdparty/zstd"
    "${GODOT_SOURCE_DIR}/thirdparty/zlib"
    "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
    "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)
set_target_properties(godot PROPERTIES
    OUTPUT_NAME godot
    SUFFIX "${GODOT_PROGRAM_SUFFIX}"
    RUNTIME_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
)
