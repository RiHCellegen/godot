# Generated from modules/gdscript/SCsub. Update this file when source lists change.

if(platform STREQUAL "android")
godot_add_object_library(godot_module_gdscript_android
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_analyzer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_byte_codegen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_cache.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_compiler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_disassembler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_function.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_helper.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_lambda_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_linter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_resource_format.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer_buffer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_functions.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_vm.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_warning.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/register_types.cpp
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

    if(editor_build)
godot_add_object_library(godot_module_gdscript_android_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_docgen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_highlighter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_translation_parser_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_extend_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_protocol.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_server.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_text_document.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_workspace.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/scene_cache.cpp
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

endif()

if(platform STREQUAL "linuxbsd")
godot_add_object_library(godot_module_gdscript_linuxbsd
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_analyzer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_byte_codegen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_cache.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_compiler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_disassembler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_function.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_helper.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_lambda_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_linter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_resource_format.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer_buffer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_functions.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_vm.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_warning.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/register_types.cpp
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

    if(editor_build)
godot_add_object_library(godot_module_gdscript_linuxbsd_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_docgen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_highlighter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_translation_parser_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_extend_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_protocol.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_server.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_text_document.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_workspace.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/scene_cache.cpp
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

endif()

if(platform STREQUAL "macos")
godot_add_object_library(godot_module_gdscript_macos
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_analyzer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_byte_codegen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_cache.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_compiler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_disassembler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_function.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_helper.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_lambda_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_linter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_resource_format.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer_buffer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_functions.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_vm.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_warning.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/register_types.cpp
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

    if(editor_build)
godot_add_object_library(godot_module_gdscript_macos_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_docgen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_highlighter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_translation_parser_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_extend_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_protocol.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_server.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_text_document.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_workspace.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/scene_cache.cpp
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

endif()

if(platform STREQUAL "web")
godot_add_object_library(godot_module_gdscript_web
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_analyzer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_byte_codegen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_cache.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_compiler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_disassembler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_function.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_helper.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_lambda_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_linter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_resource_format.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer_buffer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_functions.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_vm.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_warning.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/register_types.cpp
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

    if(editor_build)
godot_add_object_library(godot_module_gdscript_web_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_docgen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_highlighter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_translation_parser_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_extend_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_protocol.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_server.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_text_document.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_workspace.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/scene_cache.cpp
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

endif()

if(platform STREQUAL "windows")
godot_add_object_library(godot_module_gdscript_windows
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_analyzer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_byte_codegen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_cache.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_compiler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_disassembler.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_editor.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_function.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_helper.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_lambda_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_linter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_resource_format.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_tokenizer_buffer.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_callable.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_utility_functions.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_vm.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/gdscript_warning.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/register_types.cpp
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

    if(editor_build)
godot_add_object_library(godot_module_gdscript_windows_editor
    SOURCES
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_docgen.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_highlighter.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/editor/gdscript_translation_parser_plugin.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_extend_parser.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_protocol.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_language_server.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_text_document.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/gdscript_workspace.cpp
        ${GODOT_SOURCE_DIR}/modules/gdscript/language_server/scene_cache.cpp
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

endif()

if(tests)
    file(GLOB GODOT_GDSCRIPT_TEST_SOURCES CONFIGURE_DEPENDS
        "${GODOT_SOURCE_DIR}/modules/gdscript/tests/*.cpp"
    )
    if(TARGET godot_module_gdscript)
        target_sources(godot_module_gdscript PRIVATE ${GODOT_GDSCRIPT_TEST_SOURCES})
    elseif(TARGET godot_module_gdscript_${platform}_editor)
        target_sources(godot_module_gdscript_${platform}_editor PRIVATE ${GODOT_GDSCRIPT_TEST_SOURCES})
    elseif(TARGET godot_module_gdscript_${platform})
        target_sources(godot_module_gdscript_${platform} PRIVATE ${GODOT_GDSCRIPT_TEST_SOURCES})
    endif()
endif()

