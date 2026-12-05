# Generated from modules/godot_physics_2d/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_godot_physics_2d_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_direct_state_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_broad_phase_2d_bvh.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_object_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d_sat.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_joints_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_physics_server_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_shape_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_space_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_step_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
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
godot_add_object_library(godot_module_godot_physics_2d_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_direct_state_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_broad_phase_2d_bvh.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_object_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d_sat.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_joints_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_physics_server_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_shape_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_space_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_step_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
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
godot_add_object_library(godot_module_godot_physics_2d_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_direct_state_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_broad_phase_2d_bvh.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_object_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d_sat.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_joints_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_physics_server_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_shape_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_space_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_step_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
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
godot_add_object_library(godot_module_godot_physics_2d_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_direct_state_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_broad_phase_2d_bvh.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_object_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d_sat.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_joints_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_physics_server_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_shape_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_space_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_step_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_godot_physics_2d_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_area_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_direct_state_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_body_pair_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_broad_phase_2d_bvh.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_object_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_collision_solver_2d_sat.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_joints_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_physics_server_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_shape_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_space_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/godot_step_2d.cpp
        ${GODOT_SOURCE_DIR}/modules/godot_physics_2d/register_types.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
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

