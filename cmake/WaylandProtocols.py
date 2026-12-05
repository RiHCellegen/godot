"""Wayland protocol generation shared by CMake configure and the generator."""

from __future__ import annotations

import subprocess
from pathlib import Path

PROTOCOLS = [
    ("wayland", "thirdparty/wayland/protocol/wayland.xml"),
    ("tablet", "thirdparty/wayland-protocols/stable/tablet/tablet-v2.xml"),
    ("viewporter", "thirdparty/wayland-protocols/stable/viewporter/viewporter.xml"),
    ("xdg_shell", "thirdparty/wayland-protocols/stable/xdg-shell/xdg-shell.xml"),
    ("color_management", "thirdparty/wayland-protocols/staging/color-management/color-management-v1.xml"),
    ("cursor_shape", "thirdparty/wayland-protocols/staging/cursor-shape/cursor-shape-v1.xml"),
    ("fractional_scale", "thirdparty/wayland-protocols/staging/fractional-scale/fractional-scale-v1.xml"),
    ("xdg_activation", "thirdparty/wayland-protocols/staging/xdg-activation/xdg-activation-v1.xml"),
    ("xdg_system_bell", "thirdparty/wayland-protocols/staging/xdg-system-bell/xdg-system-bell-v1.xml"),
    ("xdg_toplevel_icon", "thirdparty/wayland-protocols/staging/xdg-toplevel-icon/xdg-toplevel-icon-v1.xml"),
    ("pointer_warp", "thirdparty/wayland-protocols/staging/pointer-warp/pointer-warp-v1.xml"),
    ("idle_inhibit", "thirdparty/wayland-protocols/unstable/idle-inhibit/idle-inhibit-unstable-v1.xml"),
    ("pointer_constraints", "thirdparty/wayland-protocols/unstable/pointer-constraints/pointer-constraints-unstable-v1.xml"),
    ("pointer_gestures", "thirdparty/wayland-protocols/unstable/pointer-gestures/pointer-gestures-unstable-v1.xml"),
    ("primary_selection", "thirdparty/wayland-protocols/unstable/primary-selection/primary-selection-unstable-v1.xml"),
    ("relative_pointer", "thirdparty/wayland-protocols/unstable/relative-pointer/relative-pointer-unstable-v1.xml"),
    ("text_input", "thirdparty/wayland-protocols/unstable/text-input/text-input-unstable-v3.xml"),
    ("xdg_decoration", "thirdparty/wayland-protocols/unstable/xdg-decoration/xdg-decoration-unstable-v1.xml"),
    ("xdg_foreign_v1", "thirdparty/wayland-protocols/unstable/xdg-foreign/xdg-foreign-unstable-v1.xml"),
    ("xdg_foreign_v2", "thirdparty/wayland-protocols/unstable/xdg-foreign/xdg-foreign-unstable-v2.xml"),
    ("linux_dmabuf_v1", "thirdparty/wayland-protocols/stable/linux-dmabuf/linux-dmabuf-v1.xml"),
    ("linux_explicit_synchronization_unstable_v1",
     "thirdparty/wayland-protocols/unstable/linux-explicit-synchronization/linux-explicit-synchronization-unstable-v1.xml"),
    ("fifo_v1", "thirdparty/wayland-protocols/staging/fifo/fifo-v1.xml"),
    ("commit_timing_v1", "thirdparty/wayland-protocols/staging/commit-timing/commit-timing-v1.xml"),
    ("linux_drm_syncobj_v1", "thirdparty/wayland-protocols/staging/linux-drm-syncobj/linux-drm-syncobj-v1.xml"),
    ("tearing_control_v1", "thirdparty/wayland-protocols/staging/tearing-control/tearing-control-v1.xml"),
    ("wayland-drm", "thirdparty/wayland-protocols/mesa/wayland-drm.xml"),
    ("godot_embedding_compositor", "platform/linuxbsd/wayland/godot-embedding-compositor.xml"),
]


def generate(root: Path, use_sowrap: bool) -> list[str]:
    output_dir = root / "platform/linuxbsd/wayland/protocol"
    output_dir.mkdir(parents=True, exist_ok=True)
    generated = []
    for name, relative_xml in PROTOCOLS:
        xml_path = root / relative_xml
        with open(xml_path, "rb") as xml_file:
            header = subprocess.run(
                ["wayland-scanner", "-c", "client-header"], stdin=xml_file, capture_output=True, check=True
            ).stdout.decode()
        with open(xml_path, "rb") as xml_file:
            code = subprocess.run(
                ["wayland-scanner", "-c", "private-code"], stdin=xml_file, capture_output=True, check=True
            ).stdout.decode()
        if use_sowrap:
            header = header.replace("wayland-client-core.h", "../dynwrappers/wayland-client-core-so_wrap.h")
            code = code.replace("wayland-util.h", "../dynwrappers/wayland-client-core-so_wrap.h")
        header_path = output_dir / f"{name}.gen.h"
        code_path = output_dir / f"{name}.gen.c"
        header_path.write_text(header, encoding="utf-8", newline="\n")
        code_path.write_text(code, encoding="utf-8", newline="\n")
        generated.extend([str(header_path), str(code_path)])
    return generated
