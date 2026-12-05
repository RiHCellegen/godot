# Generated from the SCons default module set. Keep in sync with modules/*/config.py.
include_guard(GLOBAL)

set(GODOT_ALL_MODULES
    astcenc
    basis_universal
    bcdec
    betsy
    bmp
    camera
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    glslang
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    lightmapper_rd
    mbedtls
    meshoptimizer
    mobile_vr
    mono
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    openxr
    raycast
    svg
    text_server_adv
    text_server_fb
    texture_streaming
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visionos_xr
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_MODULES_android
    astcenc
    basis_universal
    bcdec
    betsy
    bmp
    camera
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    glslang
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    lightmapper_rd
    mbedtls
    meshoptimizer
    mobile_vr
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    openxr
    raycast
    svg
    text_server_adv
    texture_streaming
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_MODULES_linuxbsd
    astcenc
    basis_universal
    bcdec
    betsy
    bmp
    camera
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    glslang
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    lightmapper_rd
    mbedtls
    meshoptimizer
    mobile_vr
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    openxr
    raycast
    svg
    text_server_adv
    texture_streaming
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_MODULES_macos
    astcenc
    basis_universal
    bcdec
    betsy
    bmp
    camera
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    glslang
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    lightmapper_rd
    mbedtls
    meshoptimizer
    mobile_vr
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    openxr
    raycast
    svg
    text_server_adv
    texture_streaming
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_MODULES_web
    astcenc
    basis_universal
    bcdec
    bmp
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    mbedtls
    meshoptimizer
    mobile_vr
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    svg
    text_server_adv
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_MODULES_windows
    astcenc
    basis_universal
    bcdec
    betsy
    bmp
    camera
    csg
    cvtt
    dds
    enet
    etcpak
    fbx
    freetype
    gdscript
    glslang
    gltf
    godot_physics_2d
    godot_physics_3d
    gridmap
    hdr
    interactive_music
    jolt_physics
    jpg
    jsonrpc
    ktx
    lightmapper_rd
    mbedtls
    meshoptimizer
    mobile_vr
    mp3
    msdfgen
    multiplayer
    navigation_2d
    navigation_3d
    noise
    objectdb_profiler
    ogg
    openxr
    raycast
    svg
    text_server_adv
    texture_streaming
    tga
    theora
    tilemap
    tinyexr
    upnp
    vhacd
    visual_shader
    vorbis
    webp
    webrtc
    websocket
    webxr
    xatlas_unwrap
    zip
)

set(GODOT_EDITOR_ONLY_MODULES
    betsy
    cvtt
    lightmapper_rd
    objectdb_profiler
    xatlas_unwrap
)

if(platform STREQUAL "linuxbsd")
    set(GODOT_PLATFORM_MODULES ${GODOT_MODULES_linuxbsd})
elseif(platform STREQUAL "android")
    set(GODOT_PLATFORM_MODULES ${GODOT_MODULES_android})
elseif(platform STREQUAL "macos")
    set(GODOT_PLATFORM_MODULES ${GODOT_MODULES_macos})
elseif(platform STREQUAL "web")
    set(GODOT_PLATFORM_MODULES ${GODOT_MODULES_web})
elseif(platform STREQUAL "windows")
    set(GODOT_PLATFORM_MODULES ${GODOT_MODULES_windows})
else()
    set(GODOT_PLATFORM_MODULES ${GODOT_ALL_MODULES})
endif()

if(module_raycast_enabled AND NOT arch MATCHES "^(x86_64|arm64|wasm32)$"
        AND NOT (platform STREQUAL "windows" AND arch STREQUAL "x86_32"))
    set(module_raycast_enabled OFF CACHE BOOL "" FORCE)
endif()

foreach(module IN LISTS GODOT_ALL_MODULES)
    if(module IN_LIST GODOT_PLATFORM_MODULES)
        set(_godot_module_default ON)
    else()
        set(_godot_module_default OFF)
    endif()
    if(module IN_LIST GODOT_EDITOR_ONLY_MODULES AND NOT target STREQUAL "editor")
        set(_godot_module_default OFF)
    endif()
    if(module STREQUAL "betsy" AND betsy_export_templates)
        set(_godot_module_default ON)
    endif()
    godot_option_bool(module_${module}_enabled ${_godot_module_default} "Enable module '${module}'")
endforeach()

set(GODOT_ENABLED_MODULES)
foreach(module IN LISTS GODOT_ALL_MODULES)
    if(NOT module IN_LIST GODOT_PLATFORM_MODULES)
        set(module_${module}_enabled OFF CACHE BOOL "" FORCE)
    endif()
    if(NOT target STREQUAL "editor" AND module IN_LIST GODOT_EDITOR_ONLY_MODULES)
        set(module_${module}_enabled OFF CACHE BOOL "" FORCE)
    endif()
    if(module_${module}_enabled)
        list(APPEND GODOT_ENABLED_MODULES ${module})
    endif()
endforeach()
