# Generated from modules/fbx/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_fbx_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_document.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_state.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/volk"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan"
        "${GODOT_SOURCE_DIR}/thirdparty/vulkan/include"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

godot_add_object_library(godot_module_fbx_android_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/ufbx/ufbx.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "UFBX_NO_SUBDIVISION"
        "UFBX_NO_TESSELLATION"
        "UFBX_NO_GEOMETRY_CACHE"
        "UFBX_NO_SCENE_EVALUATION"
        "UFBX_NO_INDEX_GENERATION"
        "UFBX_NO_SKINNING_EVALUATION"
        "UFBX_NO_FORMAT_OBJ"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

    if(editor_build)
godot_add_object_library(godot_module_fbx_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_fbx2gltf.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_ufbx.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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
godot_add_object_library(godot_module_fbx_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_document.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_state.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

godot_add_object_library(godot_module_fbx_linuxbsd_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/ufbx/ufbx.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "UFBX_NO_SUBDIVISION"
        "UFBX_NO_TESSELLATION"
        "UFBX_NO_GEOMETRY_CACHE"
        "UFBX_NO_SCENE_EVALUATION"
        "UFBX_NO_INDEX_GENERATION"
        "UFBX_NO_SKINNING_EVALUATION"
        "UFBX_NO_FORMAT_OBJ"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

    if(editor_build)
godot_add_object_library(godot_module_fbx_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_fbx2gltf.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_ufbx.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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
godot_add_object_library(godot_module_fbx_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_document.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_state.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

godot_add_object_library(godot_module_fbx_macos_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/ufbx/ufbx.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "UFBX_NO_SUBDIVISION"
        "UFBX_NO_TESSELLATION"
        "UFBX_NO_GEOMETRY_CACHE"
        "UFBX_NO_SCENE_EVALUATION"
        "UFBX_NO_INDEX_GENERATION"
        "UFBX_NO_SKINNING_EVALUATION"
        "UFBX_NO_FORMAT_OBJ"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_fbx_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_fbx2gltf.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_ufbx.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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
godot_add_object_library(godot_module_fbx_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_document.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_state.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

godot_add_object_library(godot_module_fbx_web_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/ufbx/ufbx.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "UFBX_NO_SUBDIVISION"
        "UFBX_NO_TESSELLATION"
        "UFBX_NO_GEOMETRY_CACHE"
        "UFBX_NO_SCENE_EVALUATION"
        "UFBX_NO_INDEX_GENERATION"
        "UFBX_NO_SKINNING_EVALUATION"
        "UFBX_NO_FORMAT_OBJ"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

    if(editor_build)
godot_add_object_library(godot_module_fbx_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_fbx2gltf.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_ufbx.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

    endif()

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_fbx_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_document.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/fbx_state.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

godot_add_object_library(godot_module_fbx_windows_src2
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/ufbx/ufbx.c
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "UFBX_NO_SUBDIVISION"
        "UFBX_NO_TESSELLATION"
        "UFBX_NO_GEOMETRY_CACHE"
        "UFBX_NO_SCENE_EVALUATION"
        "UFBX_NO_INDEX_GENERATION"
        "UFBX_NO_SKINNING_EVALUATION"
        "UFBX_NO_FORMAT_OBJ"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

    if(editor_build)
godot_add_object_library(godot_module_fbx_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_fbx2gltf.cpp
        ${GODOT_SOURCE_DIR}/modules/fbx/editor/editor_scene_importer_ufbx.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/ufbx"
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

