# Generated from platform/web/SCsub. Update this file when source lists change.

add_executable(godot
    ${GODOT_SOURCE_DIR}/platform/web/audio_driver_web.cpp
    ${GODOT_SOURCE_DIR}/platform/web/webmidi_driver.cpp
    ${GODOT_SOURCE_DIR}/platform/web/display_server_web.cpp
    ${GODOT_SOURCE_DIR}/platform/web/http_client_web.cpp
    ${GODOT_SOURCE_DIR}/platform/web/javascript_bridge_singleton.cpp
    ${GODOT_SOURCE_DIR}/platform/web/remote_debugger_peer_messageport.cpp
    ${GODOT_SOURCE_DIR}/platform/web/web_main.cpp
    ${GODOT_SOURCE_DIR}/platform/web/os_web.cpp
    ${GODOT_SOURCE_DIR}/platform/web/editor/editor_debugger_server_messageport.cpp
    ${GODOT_SOURCE_DIR}/platform/web/web_runtime.cpp
)

set(GODOT_WEB_JS_LIBS
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_audio.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_display.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_emscripten.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_fetch.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_webmidi.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_os.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_runtime.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_input.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_webgl2.js"
    "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_debugger.js"
)
if(javascript_eval)
    list(APPEND GODOT_WEB_JS_LIBS "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_javascript_singleton.js")
endif()
if(editor_build)
    list(APPEND GODOT_WEB_JS_LIBS "${GODOT_SOURCE_DIR}/platform/web/js/libs/library_godot_editor_debugger.js")
endif()
foreach(js_lib IN LISTS GODOT_WEB_JS_LIBS)
    target_link_options(godot PRIVATE "--js-library=${js_lib}")
endforeach()
target_link_options(godot PRIVATE "--post-js=${GODOT_SOURCE_DIR}/platform/web/js/patches/patch_em_gl.js")
if(module_webxr_enabled)
    target_link_options(godot PRIVATE "--js-library=${GODOT_SOURCE_DIR}/modules/webxr/native/library_godot_webxr.js")
endif()
if(module_websocket_enabled)
    target_link_options(godot PRIVATE "--js-library=${GODOT_SOURCE_DIR}/modules/websocket/library_godot_websocket.js")
endif()
if(module_webrtc_enabled)
    target_link_options(godot PRIVATE "--js-library=${GODOT_SOURCE_DIR}/modules/webrtc/library_godot_webrtc.js")
endif()
godot_link_object_libraries(godot)
target_link_libraries(godot PRIVATE godot_common ${GODOT_PLATFORM_LINK_LIBS})
target_compile_definitions(godot PRIVATE
    "CLIPPER2_ENABLED"
    "ZSTD_STATIC_LINKING_ONLY"
)
target_include_directories(godot PRIVATE
    "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
    "${GODOT_SOURCE_DIR}/thirdparty/libpng"
    "${GODOT_SOURCE_DIR}/thirdparty/zstd"
    "${GODOT_SOURCE_DIR}/thirdparty/zlib"
    "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
    "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)
set_target_properties(godot PROPERTIES
    OUTPUT_NAME godot
    SUFFIX "${GODOT_PROGRAM_SUFFIX}.js"
    RUNTIME_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
)
