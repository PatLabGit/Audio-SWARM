"""Persistent user settings stored in ``settings.json`` (no GUI dependencies).

Every reader is tolerant: a missing, unreadable or malformed file yields the
documented default. Writers merge into the existing file so keys owned by other
features (for example the translation project registry) are never discarded.
"""
from __future__ import annotations

import json
import os
import sys
from collections.abc import Iterable, Mapping

DEFAULT_GRADIENT = ("#00ff66", "#ffff00", "#ff9900", "#ff0033")
DEFAULT_THEME = "Dark"
DEFAULT_WINDOW_GEOMETRY = "1280x720"
DEFAULT_WINDOW_STATE = "normal"
MAX_RECENT_COLORS = 20

# Keys the GUI rewrites as a group on every save (see ``SettingsStore.update``).
GRADIENT_KEYS = ("save_gradient_setting", "reverse_color_map", "gradient_nodes")


def is_hex_color(value: object) -> bool:
    """True for ``#RRGGBB`` strings."""
    return (isinstance(value, str) and len(value) == 7 and value.startswith("#")
            and all(ch in "0123456789ABCDEFabcdef" for ch in value[1:]))


class SettingsStore:
    """Read and write the application's JSON settings file."""

    def __init__(self, path: str) -> None:
        self.path = str(path)

    # -- raw access -------------------------------------------------------------
    def load(self) -> dict:
        """Return the settings object, or ``{}`` when the file is missing or invalid."""
        try:
            with open(self.path, "r", encoding="utf-8") as settings_file:
                settings = json.load(settings_file)
        except (OSError, json.JSONDecodeError):
            return {}
        return settings if isinstance(settings, dict) else {}

    def update(self, changes: Mapping[str, object] | None = None,
               remove: Iterable[str] = (), *, quiet: bool = False) -> bool:
        """Merge ``changes`` into the file atomically; ``remove`` keys are dropped first.

        Returns True on success. A failed write never raises: it is reported on
        stderr (unless ``quiet``) and the previous file is left untouched.
        """
        temporary_path = self.path + ".tmp"
        try:
            settings = self.load()
            for key in remove:
                settings.pop(key, None)
            settings.update(changes or {})
            with open(temporary_path, "w", encoding="utf-8") as settings_file:
                json.dump(settings, settings_file, ensure_ascii=False, indent=4)
                settings_file.write("\n")
            os.replace(temporary_path, self.path)
            return True
        except OSError as exc:
            try:
                if os.path.exists(temporary_path):
                    os.remove(temporary_path)
            except OSError:
                pass
            if not quiet:
                print(f"Audio-SWARM: could not save settings to {self.path}: {exc}", file=sys.stderr)
            return False

    # -- typed readers -------------------------------------------------------------
    def language(self, available: Iterable[str]) -> str:
        """Saved language code, defaulting to English when unknown."""
        code = self.load().get("language", "en")
        return code if isinstance(code, str) and code in set(available) else "en"

    def theme(self, valid: Iterable[str], default: str = DEFAULT_THEME) -> str:
        """Saved interface theme, defaulting to ``default`` when unknown."""
        theme = self.load().get("theme", default)
        return theme if theme in tuple(valid) else default

    def generate_image_only(self) -> bool:
        value = self.load().get("generate_image_only", False)
        return value if isinstance(value, bool) else False

    def recent_colors(self) -> list[str]:
        """Most recently used valid HEX colours (upper-cased, newest first as stored)."""
        colors = self.load().get("recent_colors", [])
        if not isinstance(colors, list):
            return []
        return [c.upper() for c in colors if is_hex_color(c)][:MAX_RECENT_COLORS]

    def gradient(self) -> tuple[bool, list, bool]:
        """Return ``(enabled, nodes, reverse)``; defaults apply unless a gradient was saved."""
        settings = self.load()
        enabled = settings.get("save_gradient_setting", False)
        colors = settings.get("gradient_nodes", [])
        reverse = settings.get("reverse_color_map", False)
        if enabled and isinstance(colors, list) and colors:
            return True, colors, reverse
        return False, list(DEFAULT_GRADIENT), False

    def window(self) -> tuple[str, str]:
        """Saved ``(geometry, state)`` with a simple first-launch default."""
        settings = self.load()
        geometry = settings.get("window_geometry", DEFAULT_WINDOW_GEOMETRY)
        state = settings.get("window_state", DEFAULT_WINDOW_STATE)
        return (geometry if isinstance(geometry, str) else DEFAULT_WINDOW_GEOMETRY,
                state if isinstance(state, str) else DEFAULT_WINDOW_STATE)
