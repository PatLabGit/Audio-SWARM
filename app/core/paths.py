"""Filesystem locations used by the application (no GUI dependencies)."""
from __future__ import annotations

import os
from dataclasses import dataclass


def default_app_dir() -> str:
    """Return the installation directory (the folder that contains ``main.py``)."""
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


@dataclass(frozen=True)
class AppPaths:
    """Resolved directories and files that front ends share."""
    app_dir: str
    language_dir: str
    help_dir: str
    about_dir: str
    settings_path: str

    @classmethod
    def from_app_dir(cls, app_dir: str | None = None) -> "AppPaths":
        base = os.path.abspath(app_dir) if app_dir else default_app_dir()
        return cls(
            app_dir=base,
            language_dir=os.path.join(base, "languages"),
            help_dir=os.path.join(base, "help"),
            about_dir=os.path.join(base, "about"),
            settings_path=os.path.join(base, "settings.json"),
        )
