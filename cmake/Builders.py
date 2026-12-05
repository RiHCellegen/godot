"""Minimal SCons-compatible shim so the existing Godot generator scripts can be
called from CMake without importing SCons."""

from __future__ import annotations

import os


class Node:
    def __init__(self, path: str):
        self.path = os.path.abspath(path)
        self.abspath = self.path
        self.name = os.path.basename(self.path)

    def read(self) -> str:
        with open(self.path, "r", encoding="utf-8", newline="\n") as file:
            return file.read()

    def get_abspath(self) -> str:
        return self.path

    def __str__(self) -> str:
        return self.path

    def __fspath__(self) -> str:
        return self.path


class ValueNode:
    def __init__(self, value):
        self.value = value

    def read(self):
        return self.value

    def get_abspath(self) -> str:
        return str(self.value)

    def __str__(self) -> str:
        return str(self.value)


class Env(dict):
    def __init__(self, values=None, **kwargs):
        super().__init__(values or {})
        self.update(kwargs)

    def __getattr__(self, name):
        try:
            return self[name]
        except KeyError:
            raise AttributeError(name) from None

    def subst(self, value: str) -> str:
        return value

    def NoCache(self, target):
        return target

    def Dir(self, path: str) -> Node:
        return Node(path)

    def File(self, path: str) -> Node:
        return Node(path)
