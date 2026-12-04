# Unit tests are compiled into a static library and pulled in by main when
# tests=ON. Source discovery mirrors tests/SCsub.

if(scu_build)
    # The SCU generator produces one unit per batch plus exception units.
    file(GLOB GODOT_TEST_SOURCES CONFIGURE_DEPENDS
        "${CMAKE_CURRENT_SOURCE_DIR}/.scu/scu_*.gen.cpp"
    )
else()
    file(GLOB GODOT_TEST_SOURCES CONFIGURE_DEPENDS
        "${CMAKE_CURRENT_SOURCE_DIR}/*.cpp"
    )
    file(GLOB_RECURSE GODOT_TEST_SUBDIR_SOURCES CONFIGURE_DEPENDS
        "${CMAKE_CURRENT_SOURCE_DIR}/*/*.cpp"
    )
    list(APPEND GODOT_TEST_SOURCES ${GODOT_TEST_SUBDIR_SOURCES})
    list(FILTER GODOT_TEST_SOURCES EXCLUDE REGEX "/\\.scu/")
    list(FILTER GODOT_TEST_SOURCES EXCLUDE REGEX "\\.gen\\.cpp$")
endif()

godot_add_object_library(godot_tests
    SOURCES
        ${GODOT_TEST_SOURCES}
    DEFINES
        "TESTS_ENABLED"
)
