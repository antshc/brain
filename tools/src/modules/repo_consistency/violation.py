"""Shared result type for the repository consistency checks."""

from __future__ import annotations

from dataclasses import dataclass

from typing_extensions import override


@dataclass(frozen=True)
class Violation:
    """One consistency failure, naming the offending file and the problem."""

    file: str
    message: str

    @override
    def __str__(self) -> str:
        return f"{self.file}: {self.message}"
