# Generated from platform/linuxbsd/SCsub. Update this file when source lists change.

set(GODOT_PLATFORM_SOURCES
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/crash_handler_linuxbsd.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/os_linuxbsd.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/freedesktop_portal_desktop.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/freedesktop_screensaver.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/freedesktop_at_spi_monitor.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/xkbcommon-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/display_server_x11.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/key_mapping_x11.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xlib-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xcursor-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xinerama-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xinput2-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xrandr-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xrender-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/dynwrappers/xext-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/rendering_context_driver_vulkan_x11.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/gl_manager_x11_egl.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/gl_manager_x11.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/x11/detect_prime_x11.cpp
    ${GODOT_SOURCE_DIR}/thirdparty/glad/glx.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/detect_prime_egl.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/display_server_wayland.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/key_mapping_xkb.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/wayland_thread.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/wayland_embedder.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/dynwrappers/wayland-cursor-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/dynwrappers/wayland-client-core-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/dynwrappers/wayland-egl-core-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/dynwrappers/libdecor-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/rendering_context_driver_vulkan_wayland.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/egl_manager_wayland.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/egl_manager_wayland_gles.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/tts_linux.cpp
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/speechd-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/fontconfig-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/dbus-so_wrap.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/wayland.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/tablet.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/viewporter.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_shell.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/color_management.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/cursor_shape.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/fractional_scale.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_activation.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_system_bell.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_toplevel_icon.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/pointer_warp.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/idle_inhibit.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/pointer_constraints.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/pointer_gestures.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/primary_selection.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/relative_pointer.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/text_input.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_decoration.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_foreign_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/xdg_foreign_v2.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/linux_dmabuf_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/linux_explicit_synchronization_unstable_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/fifo_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/commit_timing_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/linux_drm_syncobj_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/tearing_control_v1.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/wayland-drm.gen.c
    ${GODOT_SOURCE_DIR}/platform/linuxbsd/wayland/protocol/godot_embedding_compositor.gen.c
)

if(library_type STREQUAL "executable")
    list(APPEND GODOT_PLATFORM_SOURCES "${GODOT_SOURCE_DIR}/platform/linuxbsd/godot_linuxbsd.cpp")
    add_executable(godot ${GODOT_PLATFORM_SOURCES})
    set(GODOT_LIBRARY_SUFFIX "${GODOT_PROGRAM_SUFFIX}")
else()
    list(APPEND GODOT_PLATFORM_SOURCES "${GODOT_SOURCE_DIR}/platform/linuxbsd/libgodot_linuxbsd.cpp")
    if(library_type STREQUAL "static_library")
        add_library(godot STATIC ${GODOT_PLATFORM_SOURCES})
        set(GODOT_LIBRARY_SUFFIX "${GODOT_PROGRAM_SUFFIX}.a")
    else()
        add_library(godot SHARED ${GODOT_PLATFORM_SOURCES})
        set(GODOT_LIBRARY_SUFFIX "${GODOT_PROGRAM_SUFFIX}.so")
    endif()
    set_target_properties(godot PROPERTIES POSITION_INDEPENDENT_CODE ON)
endif()

godot_link_object_libraries(godot)
target_link_libraries(godot PRIVATE ${GODOT_PLATFORM_LINK_LIBS})
target_compile_definitions(godot PRIVATE
    "RD_ENABLED"
    "MOBILE_RD_ENABLED"
    "FORWARD_RD_ENABLED"
    "SOWRAP_ENABLED"
    "TOUCH_ENABLED"
    "FONTCONFIG_ENABLED"
    "ALSA_ENABLED"
    "ALSAMIDI_ENABLED"
    "PULSEAUDIO_ENABLED"
    "_REENTRANT"
    "DBUS_ENABLED"
    "SPEECHD_ENABLED"
    "XKB_ENABLED"
    "UDEV_ENABLED"
    "SDL_ENABLED"
    "LINUXBSD_ENABLED"
    "UNIX_ENABLED"
    "_FILE_OFFSET_BITS=64"
    "X11_ENABLED"
    "LIBDECOR_ENABLED"
    "WAYLAND_ENABLED"
    "VULKAN_ENABLED"
    "GLES3_ENABLED"
    "CRASH_HANDLER_ENABLED"
    "_LIBCPP_REMOVE_TRANSITIVE_INCLUDES"
    "MINIZIP_ENABLED"
    "BROTLI_ENABLED"
    "THREADS_ENABLED"
    "CLIPPER2_ENABLED"
    "ZSTD_STATIC_LINKING_ONLY"
    "USE_VOLK"
    "VK_USE_PLATFORM_XLIB_KHR"
    "VK_USE_PLATFORM_WAYLAND_KHR"
    "VMA_EXTERNAL_MEMORY_WIN32=0"
    "GLAD_ENABLED"
    "EGL_ENABLED"
    "GLAD_GLES2"
    "GLAD_GLX_NO_X11"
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
    "${GODOT_SOURCE_DIR}/thirdparty/linuxbsd_headers/libdecor-0"
    "${GODOT_SOURCE_DIR}/thirdparty/linuxbsd_headers/wayland"
    "${GODOT_SOURCE_DIR}/thirdparty/linuxbsd_headers"
    "${GODOT_SOURCE_DIR}/platform/linuxbsd"
    "${GODOT_SOURCE_DIR}/."
)
set_target_properties(godot PROPERTIES
    OUTPUT_NAME godot
    SUFFIX "${GODOT_LIBRARY_SUFFIX}"
    RUNTIME_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
    LIBRARY_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
    ARCHIVE_OUTPUT_DIRECTORY "${GODOT_SOURCE_DIR}/bin"
)

if(debug_symbols AND separate_debug_symbols)
    add_custom_command(TARGET godot POST_BUILD
        COMMAND "${CMAKE_OBJCOPY}" --only-keep-debug "$<TARGET_FILE:godot>" "$<TARGET_FILE:godot>.debugsymbols"
        COMMAND "${CMAKE_STRIP}" --strip-debug --strip-unneeded "$<TARGET_FILE:godot>"
        COMMAND "${CMAKE_OBJCOPY}" "--add-gnu-debuglink=$<TARGET_FILE:godot>.debugsymbols" "$<TARGET_FILE:godot>"
        VERBATIM
    )
endif()
