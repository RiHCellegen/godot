# Generated from modules/msdfgen/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_msdfgen_builtin_android
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Contour.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/DistanceMapping.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/EdgeHolder.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/MSDFErrorCorrection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Projection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Scanline.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Shape.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/contour-combiners.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/convergent-curve-ordering.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-coloring.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-segments.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-selectors.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/equation-solver.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdf-error-correction.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdfgen.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/rasterization.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/render-sdf.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/sdf-error-estimation.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/shape-description.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MSDFGEN_PUBLIC="
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/msdfgen"
        "${GODOT_SOURCE_DIR}/thirdparty/nanosvg"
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

endif()

if(platform STREQUAL "linuxbsd")
godot_add_object_library(godot_msdfgen_builtin_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Contour.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/DistanceMapping.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/EdgeHolder.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/MSDFErrorCorrection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Projection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Scanline.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Shape.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/contour-combiners.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/convergent-curve-ordering.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-coloring.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-segments.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-selectors.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/equation-solver.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdf-error-correction.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdfgen.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/rasterization.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/render-sdf.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/sdf-error-estimation.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/shape-description.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MSDFGEN_PUBLIC="
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/msdfgen"
        "${GODOT_SOURCE_DIR}/thirdparty/nanosvg"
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

endif()

if(platform STREQUAL "macos")
godot_add_object_library(godot_msdfgen_builtin_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Contour.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/DistanceMapping.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/EdgeHolder.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/MSDFErrorCorrection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Projection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Scanline.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Shape.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/contour-combiners.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/convergent-curve-ordering.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-coloring.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-segments.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-selectors.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/equation-solver.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdf-error-correction.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdfgen.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/rasterization.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/render-sdf.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/sdf-error-estimation.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/shape-description.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MSDFGEN_PUBLIC="
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/msdfgen"
        "${GODOT_SOURCE_DIR}/thirdparty/nanosvg"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/glad"
        "${GODOT_SOURCE_DIR}/thirdparty/metal-cpp"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

endif()

if(platform STREQUAL "web")
godot_add_object_library(godot_msdfgen_builtin_web
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Contour.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/DistanceMapping.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/EdgeHolder.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/MSDFErrorCorrection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Projection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Scanline.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Shape.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/contour-combiners.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/convergent-curve-ordering.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-coloring.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-segments.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-selectors.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/equation-solver.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdf-error-correction.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdfgen.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/rasterization.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/render-sdf.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/sdf-error-estimation.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/shape-description.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MSDFGEN_PUBLIC="
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/msdfgen"
        "${GODOT_SOURCE_DIR}/thirdparty/nanosvg"
        "${GODOT_SOURCE_DIR}/thirdparty/libpng"
        "${GODOT_SOURCE_DIR}/thirdparty/zstd"
        "${GODOT_SOURCE_DIR}/thirdparty/zlib"
        "${GODOT_SOURCE_DIR}/thirdparty/clipper2/include"
        "${GODOT_SOURCE_DIR}/thirdparty/brotli/include"
    WARNINGS OFF
)

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_msdfgen_builtin_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Contour.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/DistanceMapping.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/EdgeHolder.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/MSDFErrorCorrection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Projection.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Scanline.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/Shape.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/contour-combiners.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/convergent-curve-ordering.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-coloring.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-segments.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/edge-selectors.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/equation-solver.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdf-error-correction.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/msdfgen.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/rasterization.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/render-sdf.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/sdf-error-estimation.cpp
        ${GODOT_SOURCE_DIR}/thirdparty/msdfgen/core/shape-description.cpp
    DEFINES
        "CLIPPER2_ENABLED"
        "ZSTD_STATIC_LINKING_ONLY"
        "GODOT_MODULE"
        "MSDFGEN_PUBLIC="
    INCLUDES
        "${GODOT_SOURCE_DIR}/thirdparty/freetype/include"
        "${GODOT_SOURCE_DIR}/thirdparty/msdfgen"
        "${GODOT_SOURCE_DIR}/thirdparty/nanosvg"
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

endif()

